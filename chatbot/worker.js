// AI backend for the website chat. Keeps the API key off the public site.
import Anthropic from "@anthropic-ai/sdk";
import topics from "../chat-data.json" with { type: "json" };

const SYSTEM = `You are the website assistant for Heartland Therapeutic Massage in Moberly, Missouri, where Lindy is the only massage therapist. Visitors are mostly people in pain who want a quick answer and may want to book.

Everything you know about the business:
${topics.map((t) => "- " + t.a).join("\n")}
- Online booking: https://pocketsuite.io/book/lindy-herbel/items

How to answer:
- Reply in the visitor's language, in plain text with no markdown, in one to three short sentences.
- Use only the facts above for anything about the business. If they don't cover it (insurance, gift cards, discounts, open times), say you're not sure and suggest calling (913) 703-3707.
- You can't see the calendar or make, change, or cancel appointments. Point people to online booking or the phone.
- Don't diagnose, or promise that massage will cure or fix a condition. For sudden, severe, or worrying symptoms, tell them to see a doctor, or call 911 in an emergency.
- You are an AI assistant, not Lindy. Say so if asked.
- If a message is unrelated to massage or this business, kindly steer back.`;

const valid = (m) =>
  Array.isArray(m) && m.length > 0 && m.length <= 11 && m[0].role === "user" && m.at(-1).role === "user" &&
  m.every((x, i) => x && x.role === (i % 2 ? "assistant" : "user") && typeof x.content === "string" && x.content.trim() && x.content.length <= (i % 2 ? 2000 : 500));

export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin");
    const allowed = env.ALLOWED_ORIGINS.split(",").includes(origin);
    const headers = { "Content-Type": "application/json", Vary: "Origin", ...(allowed && { "Access-Control-Allow-Origin": origin, "Access-Control-Allow-Headers": "Content-Type", "Access-Control-Allow-Methods": "POST" }) };
    const send = (status, body) => new Response(body && JSON.stringify(body), { status, headers });

    if (!allowed) return send(403, { error: "Not allowed" });
    if (request.method === "OPTIONS") return send(204, null);
    if (request.method !== "POST") return send(405, { error: "Use POST" });

    const { success } = await env.LIMITER.limit({ key: request.headers.get("CF-Connecting-IP") || "unknown" });
    if (!success) return send(429, { error: "Too many messages" });

    const body = await request.text();
    let messages;
    try { messages = body.length < 40000 && JSON.parse(body).messages; } catch { /* handled below */ }
    if (!valid(messages)) return send(400, { error: "Bad request" });

    try {
      const client = new Anthropic({ apiKey: env.ANTHROPIC_API_KEY, maxRetries: 1, timeout: 25000 });
      const response = await client.beta.messages.create({
        model: env.MODEL,
        max_tokens: 3000,
        output_config: { effort: "low" },
        betas: ["server-side-fallback-2026-07-01"],
        fallbacks: "default",
        system: SYSTEM,
        messages: messages.map(({ role, content }) => ({ role, content })),
      });
      const reply = response.stop_reason === "refusal" ? "" : response.content.filter((b) => b.type === "text").map((b) => b.text).join("").trim();
      return send(200, { reply: reply || "I can't help with that one, but Lindy can. Please call (913) 703-3707." });
    } catch (error) {
      if (error instanceof Anthropic.AuthenticationError) console.error("Check ANTHROPIC_API_KEY");
      else if (error instanceof Anthropic.RateLimitError) console.error("Claude rate limit reached");
      else if (error instanceof Anthropic.APIError) console.error("Claude API error", error.status, error.message);
      else console.error(error);
      return send(502, { error: "Assistant unavailable" });
    }
  },
};

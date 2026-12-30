# Turning on the AI chat

The chat window already works with built-in answers. These steps let Claude write the replies.

You need a Cloudflare account, and a Claude API key from https://platform.claude.com with billing set up. Set a monthly spend limit there first.

In a terminal, inside this `chatbot` folder:

1. `npm install`
2. `npx wrangler login`
3. `npx wrangler deploy` (prints the backend address, ending in `workers.dev`)
4. `npx wrangler secret put ANTHROPIC_API_KEY`, then paste the key when asked

Then put the backend address in `CHAT_API` near the top of `build.py`, run `python build.py`, and upload the site. The privacy policy updates itself to mention the AI service.

Never put the API key in `build.py`, `wrangler.toml`, or anywhere else in this public repository.

To change what the bot knows, edit `TOPICS` in `build.py`, rebuild, and run `npx wrangler deploy` again. The AI model is set in `wrangler.toml`.

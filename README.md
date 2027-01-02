Multi-Turn Agent Prompt Cache Drift — Live Reproduction

A 60-second reproduction script demonstrating how dynamic tool-schema ordering resets LLM prompt cache hits to 0 across multi-turn agent loops—and how byte-exact tool pinning (TokenVault AI) restores prefix caching.

4-Turn Live API Results (gemini-3.5-flash-lite, 25 Tools Shuffled/Turn)

Controlled reproduction (~6,300 input tokens/turn; 34% cached across all 4 turns):

Turn	Without Pinning (observe mode)	With TokenVault Pinning (rewrite mode)	Prefix Cache Hit
Turn 1
	0 cached tokens	0 (cache write)	0%
Turn 2
	0 cached tokens	0 (warming)	0%
Turn 3
	0 cached tokens	4,294 / 6,315 cached	68.0%
Turn 4
	0 cached tokens	4,307 / 6,325 cached	68.1%

4-Turn Live API Results (gemini-3.5-flash-lite, 25 Tools Shuffled/Turn)Export to Sheets

Run It Yourself (60 Seconds)

1. Set your API key:bash
export LLM_API_KEY="your-api-key"
Use code with caution.
2. Point the endpoint URL in ab_test.py to your OpenAI-compatible provider (or your local TokenVault endpoint at http://localhost:8000/chat/completions) and run:bash
python ab_test.py
Use code with caution.

Want to Check Your Staging or Production Agent Logs?

• Read-Only observe Mode: Run our self-hosted prompt cache stabilizer inside your own VPC (1-line base_url change, zero requests modified, no prompts or keys logged to disk) to measure your real cache hit rate.
• Free 10-Minute Cache Check / Audit: Reach out on LinkedIn or X (AUDIT) to test an observe-mode build on your staging traffic.

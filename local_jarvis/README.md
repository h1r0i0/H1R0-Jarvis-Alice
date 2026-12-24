# H1R0 Jarvis — local P0

Isolated experimental desktop core. Existing Alice webhook remains unchanged. Python 3.10+ and a running local Ollama instance are required. Install a supported model (candidate: `ollama pull qwen3.5:9b`), then run `python local_jarvis/cli.py --model qwen3.5:9b`. Model availability and hardware fit must be verified. `/exit` quits. Requests go only to loopback; keep_alive=0 requests unloading after each response. No persistent memory or tool execution yet.

## Next gates
- Audit OpenJarvis and Freefall upstream licenses, APIs and Windows support before integrating pinned versions.
- Verify Russian responses, VRAM before/after, latency and gaming coexistence on Windows 11.
- Add local speech recognition and TTS, opt-in SQLite memory, explicit confirmation for consequential desktop actions, emergency stop and gaming mode.
- Keep UI undecided. No paid APIs or cloud fallback by default.

This prototype is a baseline adapter, not an OpenJarvis integration. Windows runtime and hardware tests pending.

# Upstream audit — 2026-12-24

OpenJarvis: https://github.com/open-jarvis/OpenJarvis — Apache-2.0 per upstream README. Native Windows installer and WSL2 documented; Python 3.11–3.13 for native extension, Rust build prerequisites. Ollama supported. Sources: https://github.com/open-jarvis/OpenJarvis/blob/main/docs/getting-started/installation.md and https://ollama.com/blog/openjarvis . Documented CLI: jarvis ask -m MODEL PROMPT. Do not execute remote installer blindly. Pin a release/commit, review dependency licenses, verify local-only routing and disable cloud fallback before adoption. No runtime verification yet.

Freefall is ambiguous: https://github.com/walidboulanouar/freefall is a screen agent with Windows preview; https://github.com/colonelpanic8/freefall is an unofficial Skydive client using Rust/WebRTC. https://github.com/Dezijer/freefall-windows is a separate Windows fork with unsigned MSI. Do not assume interchangeable APIs or local-only inference. License and pinned source review pending; no code copied. Prefer independent Windows adapter until verified.

P0 existing CLI remains baseline. Next: mock Ollama HTTP tests, then pinned OpenJarvis adapter with no shell execution or cloud fallback. Windows/GPU validation remains pending. No user PC access required for unit tests.

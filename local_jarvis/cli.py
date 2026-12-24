"""P0 local prototype; no cloud calls or automatic tool execution."""
import argparse
import sys
import subprocess
from local_jarvis.speech import speak
import json
import urllib.request
import urllib.error
from pathlib import Path
from local_jarvis.memory import Memory

BASE = "http://127.0.0.1:11434"

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def request(path, payload=None):
    if path not in ('/api/tags', '/api/chat'):
        raise ValueError('Unsupported local endpoint')
    data = None if payload is None else json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(BASE + path, data=data,
                                 headers={"Content-Type": "application/json"})
    opener = urllib.request.build_opener(urllib.request.ProxyHandler({}), NoRedirect())
    with opener.open(req, timeout=180) as response:
        raw = response.read(8 * 1024 * 1024 + 1)
        if len(raw) > 8 * 1024 * 1024:
            raise ValueError('Local response too large')
        result = json.loads(raw)
        if not isinstance(result, dict):
            raise ValueError('Invalid local response')
        return result

def chat(model, messages):
    result = request("/api/chat", {"model": model, "messages": messages,
                                  "stream": False, "keep_alive": 0})
    message = result.get("message")
    if not isinstance(message, dict) or not isinstance(message.get("content"), str):
        raise ValueError("Invalid chat response")
    return message["content"]

def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, 'reconfigure'):
            stream.reconfigure(errors='backslashreplace')
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="qwen3.5:9b")
    parser.add_argument("--memory", type=Path, default=None, help="Explicit opt-in SQLite path")
    parser.add_argument("--speak", action="store_true")
    args = parser.parse_args()
    memory = Memory(args.memory, enabled=args.memory is not None)
    messages = [{"role": "system", "content": "Ты H1R0 Jarvis. Отвечай по-русски. Не утверждай, что выполнил действия, если не выполнял их."}]
    gaming = False
    try:
        models = request("/api/tags").get("models", [])
        if not any(m.get("name") == args.model for m in models):
            print("Модель не установлена. Установите её через Ollama:", args.model)
            return 1
        while True:
            prompt = input("Вы: ").strip()
            if prompt in ("/exit", "/quit"):
                return 0
            if prompt == "/gaming on":
                gaming = True
                print("Gaming mode: inference paused")
                continue
            if prompt == "/gaming off":
                gaming = False
                print("Gaming mode disabled")
                continue
            if prompt.startswith("/remember "):
                print("Saved" if memory.add(prompt[10:]) else "Memory disabled")
                continue
            if prompt == "/memories":
                print("\n".join(memory.recent()))
                continue
            if prompt == "/forget-all":
                if input("Type DELETE to clear memory: ") == "DELETE":
                    memory.clear()
                continue
            if not prompt:
                continue
            if gaming:
                print("Inference paused; use /gaming off")
                continue
            pending = messages + [{"role": "user", "content": prompt}]
            answer = chat(args.model, pending)
            print("Jarvis:", answer)
            if args.speak:
                try:
                    speak(answer[:4000], enabled=True)
                except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as exc:
                    print("Speech unavailable:", exc)
            messages = (pending + [{"role": "assistant", "content": answer}])
            messages = messages[:1] + messages[1:][-12:]
    except (EOFError, KeyboardInterrupt):
        return 0
    except (OSError, ValueError, KeyError) as exc:
        print("Ошибка локального Ollama:", exc)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())

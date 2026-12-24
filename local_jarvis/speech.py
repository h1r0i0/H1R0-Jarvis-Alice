"""Windows SAPI speech via PowerShell; no network or persistent process."""
import os
import subprocess

def speak(text, enabled=False):
    if not enabled:
        return False
    if os.name != "nt":
        raise RuntimeError("Windows SAPI is unavailable")
    if not isinstance(text, str) or not text.strip() or len(text) > 4000:
        raise ValueError("Invalid speech text")
    script = "$ErrorActionPreference='Stop'; Add-Type -AssemblyName System.Speech; $s=New-Object System.Speech.Synthesis.SpeechSynthesizer; try { $s.Speak($env:H1R0_SPEECH_TEXT) } finally { $s.Dispose() }"
    env = dict(os.environ, H1R0_SPEECH_TEXT=text)
    subprocess.run(["powershell.exe", "-NoProfile", "-NonInteractive", "-Command", script], env=env, check=True, timeout=120)
    return True

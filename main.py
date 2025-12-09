#!/usr/bin/env python3
import sys, os, json, subprocess, pyaudio, wave
from vosk import Model, KaldiRecognizer
from llama_cpp import Llama
import pyttsx3

MODEL_PATH   = "/usr/share/shade-assistant/models/vosk-model-small-en-us-0.15"
LLM_PATH     = "/usr/share/shade-assistant/models/tinyllama-1.1b-chat.Q4_K_M.gguf"
WAKE_WORD    = "shade"

print("[SYSTEM] Loading cortex...")
llm = Llama(model_path=LLM_PATH, n_ctx=2048, verbose=False)
print("[SYSTEM] Loading ears...")
model = Model(MODEL_PATH)
rec   = KaldiRecognizer(model, 16000)
engine = pyttsx3.init()
engine.setProperty('rate', 160)

def speak(text):
    print(f"[SHADE] {text}")
    engine.say(text); engine.runAndWait()

def listen():
    p = pyaudio.PyAudio()
    stream = p.open(format=pyaudio.paInt16, channels=1, rate=16000, input=True, frames_per_buffer=8000)
    stream.start_stream()
    while True:
        data = stream.read(4000, exception_on_overflow=False)
        if rec.AcceptWaveform(data):
            res = json.loads(rec.Result())
            text = res.get('text', '')
            if text: return text

def execute_skill(cmd):
    if "open office" in cmd:
        speak("Launching LibreOffice"); subprocess.Popen(["gtk-launch", "libreoffice"]); return
    if "security status" in cmd:
        speak("Checking logs"); subprocess.run(["cat", "/var/log/auth.log"]); return
    # fallback to LLM
    reply = llm.create_chat_completion(
        messages=[{"role": "system", "content": "You are Shade, a secure offline assistant. Keep answers short."},
                  {"role": "user",   "content": cmd}]
    )
    speak(reply['choices'][0]['message']['content'])

if __name__ == "__main__":
    speak("Systems online. Secure.")
    while True:
        command = listen()
        if WAKE_WORD in command:
            execute_skill(command.replace(WAKE_WORD, "").strip())

import asyncio
import edge_tts
import pygame
import os
import tempfile
import speech_recognition as sr

VOICE = "en-US-JennyNeural"


async def _generate_and_play(text):
    communicate = edge_tts.Communicate(text, VOICE)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        filename = f.name

    await communicate.save(filename)

    pygame.mixer.init()
    pygame.mixer.music.load(filename)
    pygame.mixer.music.play()

    while pygame.mixer.music.get_busy():
        await asyncio.sleep(0.1)

    pygame.mixer.music.unload()

    pygame.mixer.quit()

    if os.path.exists(filename):
        os.remove(filename)


import re

def speak(text):
    if not text:
        return

    # Convert to string
    text = str(text)

    # Remove Markdown formatting
    text = re.sub(r"[*_`#>-]", "", text)

    # Remove extra whitespace
    text = " ".join(text.split())

    # Limit length (Edge TTS can fail on very long responses)
    if len(text) > 500:
        text = text[:500]

    if len(text) == 0:
        return

    try:
        asyncio.run(_generate_and_play(text))
    except Exception as e:
        print("Voice Error:", e)
    

def listen():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:
        return recognizer.recognize_google(audio)

    except Exception:
        return None
import asyncio
import os
import re
import tempfile

import edge_tts
import pygame
import speech_recognition as sr

from backend.config import (
    VOICE,
    MAX_TTS_LENGTH,
)


async def _generate_and_play(text):
    """
    Generate speech using Edge TTS
    and play it.
    """

    communicate = edge_tts.Communicate(
        text,
        VOICE,
    )

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".mp3"
    ) as file:

        filename = file.name

    try:

        await communicate.save(filename)

        pygame.mixer.init()

        pygame.mixer.music.load(filename)

        pygame.mixer.music.play()

        while pygame.mixer.music.get_busy():
            await asyncio.sleep(0.1)

    finally:

        try:
            pygame.mixer.music.stop()
            pygame.mixer.music.unload()
            pygame.mixer.quit()
        except:
            pass

        if os.path.exists(filename):
            os.remove(filename)


def speak(text):
    """
    Convert text into speech.
    """

    if not text:
        return

    text = str(text)

    text = re.sub(
        r"[*_`#>-]",
        "",
        text,
    )

    text = " ".join(text.split())

    text = text[:MAX_TTS_LENGTH]

    if not text:
        return

    try:
        asyncio.run(
            _generate_and_play(text)
        )

    except Exception:
        pass


def listen():
    """
    Listen using microphone
    and convert speech to text.
    """

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        recognizer.adjust_for_ambient_noise(
            source,
            duration=1,
        )

        audio = recognizer.listen(
            source,
            timeout=5,
            phrase_time_limit=10,
        )

    try:

        return recognizer.recognize_google(audio)

    except Exception:

        return None
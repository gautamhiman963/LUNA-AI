import asyncio
import edge_tts

async def main():
    communicate = edge_tts.Communicate(
        "Hello Himanshu",
        "en-US-JennyNeural"
    )

    await communicate.save("hello.mp3")

asyncio.run(main())

print("Success")
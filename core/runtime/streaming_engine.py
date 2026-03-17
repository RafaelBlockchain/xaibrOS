import asyncio

class StreamingSession:
    def __init__(self, asr, tts, pipeline):
        self.asr = asr
        self.tts = tts
        self.pipeline = pipeline

        self.audio_queue = asyncio.Queue()
        self.text_queue = asyncio.Queue()
        self.response_queue = asyncio.Queue()

        self.running = True

    async def push_audio(self, chunk):
        await self.audio_queue.put(chunk)

    async def run(self):
        await asyncio.gather(
            self._asr_loop(),
            self._brain_loop(),
            self._tts_loop()
        )

    async def _asr_loop(self):
        buffer = b""

        while self.running:
            chunk = await self.audio_queue.get()
            buffer += chunk

            if len(buffer) > 16000:
                text = self.asr.partial_transcribe(buffer)
                buffer = b""

                if text:
                    await self.text_queue.put(text)

    async def _brain_loop(self):
        while self.running:
            text = await self.text_queue.get()

            result = await self.pipeline.run({"text": text})

            await self.response_queue.put(result)

    async def _tts_loop(self):
        while self.running:
            result = await self.response_queue.get()

            response_text = str(result)
            audio = self.tts.stream(response_text)

            yield audio

class RuntimeEngine:
    def __init__(self):
        self.pipeline = Pipeline()
        self.asr = ASRService()
        self.tts = TTSService()

    async def handle_audio(self, audio):
        text = self.asr.transcribe(audio)

        if not text:
            return {"json": {}, "audio": b""}

        result = await self.pipeline.run({"text": text})

        response_text = result["results"][0] if result["results"] else "ok"

        audio_out = self.tts.synthesize(str(response_text))

        return {
            "json": {
                "input": text,
                "output": response_text
            },
            "audio": audio_out
        }

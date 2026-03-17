from core.orchestration.pipeline import Pipeline
from speech.asr.service import ASRService
from speech.tts.service import TTSService

class RuntimeEngine:
    def __init__(self):
        self.pipeline = Pipeline()
        self.asr = ASRService()
        self.tts = TTSService()

    def start(self):
        pass

    async def handle_audio(self, audio):
        text = self.asr.transcribe(audio)
        result = await self.pipeline.run({"text": text})
        audio_out = self.tts.synthesize(str(result))

        return {
            "json": {"text": text, "result": result},
            "audio": audio_out
        }

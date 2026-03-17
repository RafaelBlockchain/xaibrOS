from faster_whisper import WhisperModel

class ASRService:
    def __init__(self):
        self.model = WhisperModel("base")

    def partial_transcribe(self, audio_bytes):
        segments, _ = self.model.transcribe(audio_bytes, beam_size=1)

        text = ""
        for s in segments:
            text += s.text

        return text.strip()

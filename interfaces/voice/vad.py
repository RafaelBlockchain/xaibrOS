class VAD:
    def is_speech_end(self, buffer):
        return len(buffer) > 20000

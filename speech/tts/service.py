class TTSService:
    def stream(self, text):
        for word in text.split():
            yield (word + " ").encode()

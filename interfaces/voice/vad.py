import webrtcvad

class VAD:
    def __init__(self):
        self.vad = webrtcvad.Vad(2)

    def is_speech(self, frame, sample_rate=16000):
        return self.vad.is_speech(frame, sample_rate)

    def is_speech_end(self, buffer):
        return len(buffer) > 32000

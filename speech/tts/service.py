import subprocess
import tempfile

class TTSService:
    def synthesize(self, text):
        with tempfile.NamedTemporaryFile(suffix=".wav") as f:
            subprocess.run([
                "espeak",
                text,
                "-s", "160",
                "-w", f.name
            ])
            f.seek(0)
            return f.read()

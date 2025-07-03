import os
import subprocess
from pathlib import Path

class Video:
    def __init__(self, paths, commands, abspath):
        self.paths = paths
        self.abspath = abspath
        self.commands = commands
        self.dir = self.get_video_dir()
        self.name = self.get_video_name()

        self.frame_name = os.path.join(paths["thumbnails"], f"{self.name}.png")

    def get_video_dir(self):
        return os.path.dirname(os.path.abspath(self.abspath))

    def get_video_name(self):
        return Path(self.abspath).stem
    
    def extract_frame(self, start_time="00:00:03"):
        print("[*] Extracting a frame from the downloaded video.")

        output_path = os.path.join(self.paths["thumbnails"], f"{self.name}.png")

        subprocess.run(
            ["ffmpeg", "-ss", start_time, "-i", self.abspath, "-y", "-frames:v", "1", output_path],
            stderr=subprocess.DEVNULL
        )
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
        
    @staticmethod
    def get_current_video_index(paths):
        
        index = 0
        with open(paths["index_file"]) as index_file:
            index = index_file.read()
        return int(index)
    
    @staticmethod
    def get_videos(commands, paths):
        videos_path = (paths["videos"])

        videos = os.listdir(videos_path)

        return [Video(paths=paths ,abspath=os.path.join(videos_path, video), commands=commands) for video in videos if video.endswith(".mp4")] 

    @staticmethod
    def video_by_index(videos, index):
        return Video()
    

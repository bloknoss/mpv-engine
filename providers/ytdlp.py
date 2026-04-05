
from core.video import Video
import subprocess
import os
import re

def safe_filename(name: str, max_len: int = 180) -> str:
    name = name.strip()
    name = name.replace("/", " - ").replace("\\", " - ")
    name = re.sub(r'[:*?"<>|\n\r\t|]', " ", name)
    name = re.sub(r"\s+", " ", name).strip()
    return name[:max_len]


class YtDlp:
    def __init__(self, url, paths, commands, max_video_duration):
        self.url = url
        self.paths = paths
        self.commands = commands
        self.video_name = self.get_video_name()
        self.engine_directory = paths["root"]
        self.max_video_duration = max_video_duration
        self.dest_path = os.path.join(self.paths["videos"], f'{safe_filename(self.video_name)}.mp4')
    
    def get_video_name(self):
        return subprocess.run(
            ["yt-dlp", "--print", "%(title)s", self.url],
            capture_output=True, text=True, check=True
        ).stdout.strip()
 
    
    def download_video(self, timestamp = "0:00", time_delay = "5"):
        result = subprocess.run(
            ["yt-dlp", "--youtube-skip-dash-manifest", "-g", self.url],
            capture_output=True, text=True, check=True
        )
        
        urls = result.stdout.strip().split("\n")    

        video_url, audio_url = urls[:2]
        
        ffmpeg_cmd = [
            "ffmpeg",
            "-ss", timestamp,
            "-i", video_url,
            "-i", audio_url,
            "-y",
            "-ss", time_delay,
            "-map", "0:v",
            "-map", "1:a",
            "-c:v", "libx264",
            "-c:a", "aac",
            "-t", self.max_video_duration,
            self.dest_path
        ]
        try:
            subprocess.run(ffmpeg_cmd, capture_output=True, text=True, check=True)
        except subprocess.CalledProcessError as e:
            print("FFMPEG STDOUT:\n", e.stdout)
            print("FFMPEG STDERR:\n", e.stderr)
        
    def get_video(self):
        return Video(paths=self.paths, commands=self.commands, abspath=self.dest_path)
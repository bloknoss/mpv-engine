from core.video import Video
import subprocess
import os

class YtDlp:
    def __init__(self, url, engine_directory, commands, max_video_duration):
        self.url = url
        self.commands = commands
        self.video_name = self.get_video_name()
        self.engine_directory = engine_directory
        self.max_video_duration = max_video_duration
        self.dest_path = os.path.join(self.engine_directory, "videos", f'{self.video_name}.mp4')
    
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

        subprocess.run(ffmpeg_cmd, capture_output=True, check=True) 
        
    def get_video(self):
        return Video(engine_directory=self.engine_directory, commands=self.commands, abspath=self.dest_path)
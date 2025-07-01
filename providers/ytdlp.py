import subprocess
import os

class YtDlp:
    def __init__(self, url, output_directory="/home/$USER/.wallpapers"):
        self.url = url
        self.video_name = self.get_video_name()
        self.output_directory = os.path.expandvars(output_directory)
        self.dest_path = os.path.join(self.output_directory, "videos", f'{self.video_name}.mp4')
    
    def get_video_name(self):
        return subprocess.run(
            ["yt-dlp", "--print", "%(title)s", self.url],
            capture_output=True, text=True, check=True
        ).stdout.strip()
 
    
    def download_video(self, timestamp = "0:00", time_delay = "5", length = "30"):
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
            "-t", length,
            self.dest_path
        ]

        subprocess.run(ffmpeg_cmd, check=True) 
        
    def get_video(self):
        return Video(self.dest_path)
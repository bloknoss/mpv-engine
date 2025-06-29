import subprocess
import os

class Downloader:
    def __init__(self, url):
        self.url = url
        self.downloader = self.get_downloader()
    
    def get_downloader(self):
        if "youtu.be" in self.url or "youtube.com" in self.url:  
            return _ytdlp(self.url)
        elif "steamcommunity.com" in self.url:
            return _steamcmd(self.url)
        else:
            raise Exception("Invalid video provider, currently compatible with Youtube and SteamCMD (Wallpaper Engine Workshop) ")
    
    def download_video(self):
        self.downloader.download_video()
    

class _ytdlp:
    def __init__(self, url, ouput_directory="/home/$USER/"):
        self.url = url
        self.video_name = self.get_video_name()
        self.output_directory = ouput_directory
    
    def get_video_name(self):
        return subprocess.run(
            ["yt-dlp", "--print", "%(title)s", self.url],
            capture_output=True, text=True, check=True
        ).stdout.strip()
 
    
    def download_video(self, timestamp = "0:00", time_delay = "5", length = "10"):
        urls = subprocess.getoutput(f'yt-dlp --youtube-skip-dash-manifest -g "{self.url}"').split('\n')
        os.system(f'ffmpeg -ss {timestamp} -i "{urls[0]}" -ss {timestamp} -i "{urls[1]}" -y -ss {time_delay} -map 0:v -map 1:a -c:v libx264 -c:a aac -t {length} "{self.output_directory + self.video_name}.mp4"')
        
class _steamcmd:
    def __init__(self, url, output_directory="/home/$USER/"):
        self.app_id = "431960"
        self.url = url
        self.output_directory = output_directory

    def download_video():
        print("not yet implemented")
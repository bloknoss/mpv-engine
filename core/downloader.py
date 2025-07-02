from providers.steamcmd import SteamCMD
from providers.ytdlp import YtDlp 
import argparse
import os

class Downloader:
    def __init__(self, engine_directory, commands, steam_user, max_video_duration, url):
        self.url = url
        self.commands = commands
        self.steam_user = steam_user
        self.max_video_duration = max_video_duration
        self.engine_directory = os.path.expandvars(engine_directory)

        self.downloader = self.get_downloader()
    
    def get_downloader(self):
        if "youtu.be" in self.url or "youtube.com" in self.url:  
            return YtDlp(engine_directory=self.engine_directory, url=self.url, commands=self.commands,max_video_duration=self.max_video_duration)
        elif "steamcommunity.com" in self.url:
            return SteamCMD(engine_directory=self.engine_directory, commands=self.commands ,steam_user=self.steam_user,url=self.url)
        else:
            raise Exception("Invalid video provider, currently compatible with Youtube and SteamCMD (Wallpaper Engine Workshop) ")
    
    def download_video(self):
        print("[*] Starting the video download process.")
        self.downloader.download_video()
        print("[*] The video has been successfully downloaded.")

    def get_video(self):
        return self.downloader.get_video()
    
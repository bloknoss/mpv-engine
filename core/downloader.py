from providers.steamcmd import SteamCMD
from providers.ytdlp import YtDlp 

class Downloader:
    def __init__(self, url):
        self.url = url
        self.downloader = self.get_downloader()
    
    def get_downloader(self):
        if "youtu.be" in self.url or "youtube.com" in self.url:  
            return YtDlp(self.url)
        elif "steamcommunity.com" in self.url:
            return SteamCMD(self.url)
        else:
            raise Exception("Invalid video provider, currently compatible with Youtube and SteamCMD (Wallpaper Engine Workshop) ")
    
    def download_video(self):
        self.downloader.download_video()

    def get_video():
        self.downloader.get_video()
    
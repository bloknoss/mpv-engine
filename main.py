import subprocess
import os
from core.downloader import Downloader
from core.video import Video

from dotenv import load_dotenv

load_dotenv()

def main():
    steam_user = os.getenv("STEAM_USER")
    engine_directory = os.getenv("ENGINE_DIRECTORY")
    max_video_duration = os.getenv("MAX_VIDEO_DURATION")
    
    test = Downloader(engine_directory=engine_directory, steam_user=steam_user, url='https://steamcommunity.com/sharedfiles/filedetails/?id=2684805996&searchtext=',max_video_duration=max_video_duration)
    test.download_video()
    test.get_video().extract_frame()
    
if __name__ == '__main__':
    main()
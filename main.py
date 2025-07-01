from core.downloader import Downloader
from dotenv import load_dotenv
import subprocess
import argparse
import os

load_dotenv()

def main():
    # ENV Variables
    steam_user = os.getenv("STEAM_USER")
    engine_directory = os.getenv("ENGINE_DIRECTORY")
    max_video_duration = os.getenv("MAX_VIDEO_DURATION")
    
    # Argument parser
    parser = argparse.ArgumentParser(description="Steam Workshop Video Downloader")

    parser.add_argument(
        "-p", "--play",
        action="store_true",
        help="Play the video after downloading"
    )

    parser.add_argument(
        "-u", "--url",
        help="Video URL"
    )


    # Parsed Arguments
    args = parser.parse_args()

    if args.play:
        print("flagged")
        
    # 
    if False:
        test = Downloader(engine_directory=engine_directory, steam_user=steam_user, url=args.url, max_video_duration=max_video_duration)
        test.download_video()
        test.get_video().extract_frame()
    
if __name__ == '__main__':
    main()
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
    player_group = parser.add_mutually_exclusive_group()

    parser.add_argument(
        "-u", "--url",
        help="Video URL"
    )
    
    player_group.add_argument(
        "-p", "--play",
        action="store_true",
        help="plays the last selected video"
    )
    
    player_group.add_argument(
        "-b", "--backward",
        action="store_true",
        help="plays the previous video in the list"
    )

    player_group.add_argument(
        "-f", "--forward",
        action="store_true",
        help="plays the next video in the list"
    )


    # Parsed Arguments
    args = parser.parse_args()

    # Args checking  
    if args.url:
        downloader = Downloader(engine_directory=engine_directory, steam_user=steam_user, url=args.url, max_video_duration=max_video_duration)
        downloader.download_video()
        downloader.get_video().extract_frame()

    # Clear the terminal
    print(chr(27) + "[2J")
        
if __name__ == '__main__':
    main()
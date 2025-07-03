from core.downloader import Downloader
from dotenv import load_dotenv
from core.setup import Setup
from core.player import Player
import subprocess
import argparse
import json
import os

load_dotenv()

def test():
    json_data = None
    
    with open("scripts.json", "r") as file:
        json_data = json.load(file)
        

def main():
    # ENV Variables
    steam_user = os.getenv("STEAM_USER")
    engine_directory = os.path.expandvars(os.getenv("ENGINE_DIRECTORY"))
    max_video_duration = os.getenv("MAX_VIDEO_DURATION")
    
    commands_json = None
    with open("scripts.json", "r") as file:
        commands_json = json.load(file)
    
    setup = Setup(engine_directory=engine_directory)
    paths = setup.paths
    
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
        help="toggle play or pause"
    )

    player_group.add_argument(
        "-b", "--backward",
        action="store_true",
        help="play the previous video"
    )

    player_group.add_argument(
        "-f", "--forward",
        action="store_true",
        help="play the next video"
    )
    
    # Parsed Arguments
    args = parser.parse_args()

    # Setting up the directory structure for MPV Engine
    if not setup.check_setup():
        try:
            print("[!] Directory structure could not be found, creating structure.")
            setup.create_directory_structure()
        except Exception as ex:
            print(f"[!] There was an error during the setup, dumping error trace:\n{ex}")
            exit()
            

    # Args checking  
    if args.url:
        downloader = Downloader(paths=paths, commands=commands_json,steam_user=steam_user, url=args.url, max_video_duration=max_video_duration)
        downloader.download_video()
        video = downloader.get_video()
        video.extract_frame()

    
    if args.play:
        if video == None:
            ""
            
        Player.play_video(video)
        

    # Clear the terminal
    #os.system('cls' if os.name == 'nt' else 'clear')
         
if __name__ == '__main__':
    main()
from urllib.parse import parse_qs, urlparse
from bs4 import BeautifulSoup
from core.video import Video
import subprocess
import requests 
import shutil
import json
import os

class SteamCMD:
    app_id = "431960"

    def __init__(self, url, output_directory="/home/$USER/.wallpapers"):
        self.url = url
        self.output_directory = os.path.expandvars(output_directory)
        self.video_name = self.get_video_name()
        self.video_id = self.get_video_id()
        self.file_path = self.get_file_path()
    
    def get_video_id(self):
        query = urlparse(self.url).query
        params = parse_qs(query)
        return params["id"][0]

    def get_video_name(self):
        response = requests.get(url=self.url)
        soup = BeautifulSoup(response.content, 'html.parser')

        raw_name = soup.find('div',class_='workshopItemTitle').text.strip()
        
        return raw_name

    def get_file_name(self):
        json_file = [file for file in os.listdir(self.file_path) if file.endswith(".json")][0]

        with open(f'{self.file_path}/{json_file}') as json_data:
            json_file = json.load(json_data)
        
        return json_file["file"]

    def get_file_path(self):
        return os.path.join(
            self.output_directory,
            "steamcmd",
            "steamapps",
            "workshop",
            "content",
            self.app_id,
            self.video_id
        )

    def download_video(self):
        download_cmd = [
            "steamcmd",
            "+force_install_dir", os.path.join(self.output_directory, "steamcmd"),
            "+login", "blknss_",
            "+workshop_download_item", self.app_id, self.video_id,
            "+quit"
        ]

        # Execute the command
        subprocess.run(download_cmd, check=True)
        
        # SteamCMD Path
        steamcmd_path = os.path.join(self.output_directory, "steamcmd")

        # Find the downloaded file
        file_name = self.get_file_name()
        source_path = os.path.join(self.file_path, file_name)
        dest_path = os.path.join(self.output_directory, "videos", f"{self.video_name}.mp4")

        # Move to the correct folder 
        shutil.move(source_path, dest_path)

        # Delete the SteamCMD folder
        shutil.rmtree(steamcmd_path)
    
    def get_video(self):
        return Video(os.path.join(self.output_directory, "videos", f'{self.video_name}.mp4)'))
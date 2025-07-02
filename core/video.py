import os
import subprocess
from pathlib import Path

class Video:
    def __init__(self, engine_directory, commands, abspath):
        self.abspath = abspath
        self.commands = commands
        self.dir = self.get_video_dir()
        self.name = self.get_video_name()
        self.engine_directory = engine_directory

    def get_video_dir(self):
        return os.path.dirname(os.path.abspath(self.abspath)) 

    def get_video_name(self):
        return Path(self.abspath).stem
    
    def play_video(self):
        is_running = subprocess.run(
            "ps aux | awk '{print $11'} | grep 'mpvpaper'", shell=True, text=False,capture_output=True
        ).returncode == 0
                
        if is_running == True:
            set_wallpaper_command = f"echo 'loadfile \"{
            self.abspath}\"' | socat - /tmp/mpv-socket&"
        else:
            set_wallpaper_command = f'mpvpaper -o "no-audio --loop-playlist input-ipc-server=/tmp/mpv-socket" "*" "{
            self.abspath}"&'

        os.system(set_wallpaper_command)

        for entry in self.commands:
            print(entry["command"])
    

    def extract_frame(self, start_time="00:00:03"):
        print("[*] Extracting a frame from the downloaded video.")

        output_path = os.path.join(self.engine_directory, "images", ".thumbnails", f"{self.name}.png")

        subprocess.run(
            ["ffmpeg", "-ss", start_time, "-i", self.abspath, "-y", "-frames:v", "1", output_path],
            stderr=subprocess.DEVNULL
        )
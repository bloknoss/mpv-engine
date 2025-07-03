import subprocess
import os
from core.video import Video

class Player:
   
    @staticmethod 
    def play_video(video):
        if Player.is_currently_playing():
            set_wallpaper_command = f"echo 'loadfile \"{video.abspath}\"' | socat - /tmp/mpv-socket"
        else:
            set_wallpaper_command = f'mpvpaper -o "no-audio --loop-playlist input-ipc-server=/tmp/mpv-socket" "*" "{video.abspath}"'

        subprocess.Popen(set_wallpaper_command, 
                            shell=True,
                            stdout=subprocess.DEVNULL,
                            stderr=subprocess.DEVNULL,
                            stdin=subprocess.DEVNULL,
                            preexec_fn=os.setsid)


        for entry in video.commands:
            try:
                command = entry["command"].replace("${image_path}", f"\"{video.frame_name}\"").replace("${video_path}", f"\"{video.abspath}\"")
            
                print(f"[*] Executing script {entry["name"]}: {entry["description"]}")

                subprocess.Popen(command, 
                                shell=True,
                                stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL,
                                stdin=subprocess.DEVNULL,
                                preexec_fn=os.setsid)

            except Exception as e:
                print(f"[!] There was an error running the script {entry["name"]}\n[!] Error trace {e}")

    @staticmethod
    def toggle_pause():
        subprocess.run(
            "echo 'cycle pause' | socat - /tmp/mpv-socket",
            check=True
        )        
        
    @staticmethod
    def is_currently_playing():
        return subprocess.run(
            "ps aux | awk '{print $11'} | grep 'mpvpaper'", shell=True, text=False,capture_output=True
        ).returncode == 0

    
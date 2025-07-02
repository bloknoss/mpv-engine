import subprocess

class Player:
    def __init__(self, paths):
        self.paths = paths
        
    def get_current_video(self):
        ""
    
    def toggle_pause(self):
        subprocess.run(
            "echo 'cycle pause' | socat - /tmp/mpv-socket",
            check=True
        )        
        

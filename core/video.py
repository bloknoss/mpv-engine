import os


class Video:
    def __init__(self, abspath):
        self.abspath = abspath
        self.dir = self.get_video_dir()
        self.name = self.get_video_name()

    def get_video_dir(self):
        return os.path.dirname(os.path.abspath(self.abspath)) 

    def get_video_name(self):
        return os.path.basename(self.abspath)

    def extract_frame(input_file, output_file, start_time):
        subprocess.run(
            ["ffmpeg", "-ss", start_time, "-i", input_file, "-frames:v", "1", output_file]
        )
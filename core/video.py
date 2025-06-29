
class video:
    def __init__(self, abspath):
        self.dir = self.get_video_dir()
        self.name = self.get_video_name()
        self.extension = self.get_video_extension() 

    def get_video_dir(self):
        return ""

    def get_video_name(self):
        return ""        
    
    def get_video_extension(self):
        return ""

    def extract_frame(input_file, output_file, start_time):
        subprocess.run(
            ["ffmpeg", "-ss", start_time, "-i", input_file, "-frames:v", "1", output_file]
        )
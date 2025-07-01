import subprocess

def convertVideo(input_file, output_file, start_time):
    subprocess.run(
        ["ffmpeg", "-ss", start_time, "-i", input_file, "-frames:v", "1", f"\"{output_file}\""]
    )
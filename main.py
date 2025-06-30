import subprocess
from core.downloader import Downloader

def main():
    test = Downloader('https://www.youtube.com/watch?v=CJV3smN6-qs')
    test.download_video()
    
if __name__ == '__main__':
    main()
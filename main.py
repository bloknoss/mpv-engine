import subprocess
from core.downloader import Downloader

def main():
    test = Downloader("https://youtu.be/baYdblK9_oY?si=-NMn5hvRksHJEuuo")
    test.download_video()

if __name__ == '__main__':
    main()

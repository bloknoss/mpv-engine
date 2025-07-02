from pathlib import Path
import os

class Setup:
    
    def __init__(self, engine_directory):
        self.engine_directory = engine_directory
        self.paths = self.define_paths()
        
    def define_paths(self):
        return {
            "root": Path(self.engine_directory),
            "videos": Path(os.path.join(self.engine_directory, "videos")),
            "images": Path(os.path.join(self.engine_directory, "images")),
            "thumbnails": Path(os.path.join(self.engine_directory, "images", ".thumbnails")),
            "index_file": Path(os.path.join(self.engine_directory, "videos", ".index"))
        } 
        
    def create_directory_structure(self):
        index_file = Path(self.paths["index_file"])

        for key, path in self.paths.items():
            if not path.is_dir() and key != "index_file":
                path = Path(path)
                path.mkdir(parents=True, exist_ok=True)
                print(f"[*] Created directory: {path.absolute()}")
        
        
        if not index_file.is_file():
            index_file.write_text("0")
            print(f"[*] Created index file: {path.absolute()}")

    def check_setup(self):
        for key, path in self.paths.items():
            path = Path(path)
            if not path.exists():
                return False
        
        return True
       
        
        
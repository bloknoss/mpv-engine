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
    
    @staticmethod
    def get_current_video_index(paths):
        index = 0

        with open(paths["index_file"]) as index_file:
            index = index_file.read()

        return int(index)
    
    @staticmethod
    def append_index(paths, max_value, instruction):
        path = paths["index_file"]

        # Ensure file exists with a default value
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                f.write("0")


        with open(path, "r+", encoding="utf-8") as f:
            raw = f.read().strip()
            current_index = int(raw) if raw else 0

            if instruction == "increase":
                new_index = 0 if current_index >= max_value - 1 else current_index + 1
            elif instruction == "decrease":
                new_index = max_value - 1 if current_index <= 0 else current_index - 1
            else:
                raise ValueError(f"Unknown instruction: {instruction!r}")

            # Overwrite the file contents
            f.seek(0)
            f.write(str(new_index))
            f.truncate()
            f.flush()

            return new_index

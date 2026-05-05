import zipfile
import os
import shutil

class MangaLogic:
    def __init__(self, cache_dir="temp_cache"):
        self.cache_dir = os.path.abspath(cache_dir)
        self.reset_cache()

    def reset_cache(self):
        if os.path.exists(self.cache_dir):
            shutil.rmtree(self.cache_dir)
        os.makedirs(self.cache_dir)

    def get_pages(self, file_path):
        self.reset_cache()
        try:
            with zipfile.ZipFile(file_path, 'r') as archive:
                archive.extractall(self.cache_dir)
            
            files = [f for f in os.listdir(self.cache_dir) 
                     if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
            files.sort() # Pour avoir l'ordre : page 1, 2, 3...
            return [os.path.join(self.cache_dir, f) for f in files]
        except Exception as e:
            print(f"Erreur extraction : {e}")
            return []
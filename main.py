import sys
from PyQt6.QtWidgets import QApplication, QFileDialog
from ui import MangaUI      # Importation depuis ui.py
from logic import MangaLogic # Importation depuis logic.py

class MainApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.ui = MangaUI()
        self.logic = MangaLogic()
        self.pages = []
        self.current_page = 0

        self.ui.btn_next.clicked.connect(self.next_page)
        self.ui.btn_prev.clicked.connect(self.prev_page)
        
        self.load_manga()
        self.ui.show()
        sys.exit(self.app.exec())

    def load_manga(self):
        file_path, _ = QFileDialog.getOpenFileName(None, "Choisis ton manga", "", "Manga (*.cbz *.zip)")
        if file_path:
            self.pages = self.logic.get_pages(file_path)
            if self.pages:
                self.current_page = 0
                self.ui.update_image(self.pages[self.current_page])

    def next_page(self):
        if self.current_page < len(self.pages) - 1:
            self.current_page += 1
            self.ui.update_image(self.pages[self.current_page])

    def prev_page(self):
        if self.current_page > 0:
            self.current_page -= 1
            self.ui.update_image(self.pages[self.current_page])

if __name__ == "__main__":
    MainApp()
from PyQt6.QtWidgets import QSystemTrayIcon, QMenu, QApplication, QStyle
from PyQt6.QtGui import QAction, QIcon
import os
from utils.resource_path import resource_path

class TrayIcon(QSystemTrayIcon):
    def __init__(self, parent=None):
        super().__init__(parent)
        
        icon_path = resource_path("app_icon.png")
        if os.path.exists(icon_path):
            self.setIcon(QIcon(icon_path))
        else:
            self.setIcon(QApplication.style().standardIcon(QStyle.StandardPixmap.SP_ComputerIcon))
        self.setVisible(True)
        
        # Menu
        self.menu = QMenu()
        
        self.action_new = QAction("New Note")
        self.menu.addAction(self.action_new)
        
        self.action_show_hide = QAction("Show/Hide All")
        self.menu.addAction(self.action_show_hide)
        
        self.menu.addSeparator()
        
        self.action_settings = QAction("Settings")
        self.menu.addAction(self.action_settings)
        
        self.action_exit = QAction("Exit")
        self.menu.addAction(self.action_exit)
        
        self.setContextMenu(self.menu)

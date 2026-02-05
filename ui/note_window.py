from PyQt6.QtWidgets import QMainWindow, QTextEdit, QVBoxLayout, QWidget, QSizeGrip, QMenu, QFileDialog, QLineEdit, QHBoxLayout, QPushButton
from PyQt6.QtGui import QAction, QKeySequence, QIcon
from PyQt6.QtCore import Qt, pyqtSignal
import os
import uuid
from utils.resource_path import resource_path

class NoteWindow(QMainWindow):
    content_changed = pyqtSignal(str, str) 
    geometry_changed = pyqtSignal(str, int, int, int, int) 
    focus_lost = pyqtSignal(str) 
    
    new_note_requested = pyqtSignal()
    settings_requested = pyqtSignal()
    hide_note_requested = pyqtSignal(str) 
    hide_all_requested = pyqtSignal()
    delete_requested = pyqtSignal()
    quit_requested = pyqtSignal()

    def __init__(self, note_id=None, content="", x=100, y=100, w=300, h=200):
        super().__init__()
        
        self.note_id = note_id if note_id else str(uuid.uuid4())
        
        self.setWindowTitle("Widget Note")
        icon_path = resource_path("app_icon.png")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        self.resize(w, h)
        self.move(x, y)
        
        self.setup_shortcuts()
        
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.Tool)
        
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        
        self.central_widget = QWidget()
        self.central_widget.setStyleSheet("background-color: rgba(255, 255, 220, 240); border-radius: 10px; border: 1px solid #ccc;")
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)
        self.layout.setContentsMargins(10, 10, 10, 10)
        self.layout.setSpacing(5)

        self.search_widget = QWidget()
        self.search_widget.setVisible(False)
        self.search_layout = QHBoxLayout(self.search_widget)
        self.search_layout.setContentsMargins(0, 0, 0, 0)
        
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Find...")
        self.search_input.returnPressed.connect(self.find_next)
        self.search_layout.addWidget(self.search_input)
        
        self.btn_next = QPushButton("▼")
        self.btn_next.setFixedSize(20, 20)
        self.btn_next.clicked.connect(self.find_next)
        self.search_layout.addWidget(self.btn_next)
        
        self.btn_prev = QPushButton("▲")
        self.btn_prev.setFixedSize(20, 20)
        self.btn_prev.clicked.connect(self.find_prev)
        self.search_layout.addWidget(self.btn_prev)
        
        self.btn_close_search = QPushButton("✕")
        self.btn_close_search.setFixedSize(20, 20)
        self.btn_close_search.clicked.connect(lambda: self.search_widget.hide())
        self.search_layout.addWidget(self.btn_close_search)
        
        self.layout.addWidget(self.search_widget)
        
        # Area del texto
        self.text_edit = QTextEdit()
        self.text_edit.setFrameStyle(0)
        self.text_edit.setStyleSheet("background: transparent; font-family: Segoe UI; font-size: 14px;")
        self.text_edit.setPlaceholderText("New Note...")
        self.text_edit.setText(content)
        self.text_edit.textChanged.connect(self.on_text_changed)
        
        # Menu
        self.text_edit.setContextMenuPolicy(Qt.ContextMenuPolicy.CustomContextMenu)
        self.text_edit.customContextMenuRequested.connect(self.show_context_menu)
        
        self.layout.addWidget(self.text_edit)
        
        self.sizegrip = QSizeGrip(self.central_widget)
        self.sizegrip.setStyleSheet("width: 10px; height: 10px; background: transparent;")
        
        self.offset = None

    def show_context_menu(self, pos):
        menu = self.text_edit.createStandardContextMenu()
        menu.addSeparator()
        
        action_search = menu.addAction("Find...")
        action_search.setShortcut(QKeySequence("Ctrl+F"))
        action_search.triggered.connect(self.toggle_search)
        
        action_export = menu.addAction("Export to .txt")
        action_export.triggered.connect(self.export_note)
        
        menu.addSeparator()
        
        action_delete = menu.addAction("Delete Note")
        action_delete.triggered.connect(self.delete_requested.emit)
        
        menu.exec(self.text_edit.mapToGlobal(pos))

    def toggle_search(self):
        self.search_widget.setVisible(not self.search_widget.isVisible())
        if self.search_widget.isVisible():
            self.search_input.setFocus()
            self.search_input.selectAll()

    def find_next(self):
        text = self.search_input.text()
        if text:
            self.text_edit.find(text)

    def find_prev(self):
        text = self.search_input.text()
        if text:
            self.text_edit.find(text, QTextEdit.FindFlag.FindBackward)

    def export_note(self):
        filename, _ = QFileDialog.getSaveFileName(self, "Export Note", "", "Text Files (*.txt);;Markdown (*.md)")
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(self.text_edit.toPlainText())
            except Exception as e:
                print(f"Export failed: {e}")


    def on_text_changed(self):
        self.content_changed.emit(self.note_id, self.text_edit.toPlainText())

    def focusOutEvent(self, event):
        self.focus_lost.emit(self.note_id)
        super().focusOutEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.offset = event.position().toPoint()
        super().mousePressEvent(event)

    def mouseMoveEvent(self, event):
        if self.offset is not None and event.buttons() == Qt.MouseButton.LeftButton:
            self.move(self.pos() + event.position().toPoint() - self.offset)
            self.emit_geometry()
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):
        self.offset = None
        self.emit_geometry()
        super().mouseReleaseEvent(event)
        
    def resizeEvent(self, event):
        rect = self.rect()
        self.sizegrip.move(rect.right() - self.sizegrip.width(), rect.bottom() - self.sizegrip.height())
        self.emit_geometry()
        super().resizeEvent(event)
    
    def emit_geometry(self):
        self.geometry_changed.emit(self.note_id, self.x(), self.y(), self.width(), self.height())
    
    def set_always_on_top(self, always_on_top: bool):
        flags = self.windowFlags()
        if always_on_top:
            flags |= Qt.WindowType.WindowStaysOnTopHint
        else:
            flags &= ~Qt.WindowType.WindowStaysOnTopHint
        
        self.setWindowFlags(flags)
        self.show()

    def apply_settings(self, settings):
        self.setWindowOpacity(settings.get("opacity", 0.9))
        
        theme = settings.get("theme", "light")
        if theme == "dark":
            bg_color = "rgba(40, 40, 40, 240)"
            text_color = "white"
        else:
            bg_color = "rgba(255, 255, 220, 240)"
            text_color = "black"
            
        self.central_widget.setStyleSheet(f"background-color: {bg_color}; border-radius: 10px; border: 1px solid #ccc;")
        self.text_edit.setStyleSheet(f"background: transparent; font-family: Segoe UI; font-size: 14px; color: {text_color};")

    def setup_shortcuts(self):
        # (Ctrl+N)
        self.shortcut_new = QAction("New Note", self)
        self.shortcut_new.setShortcut(QKeySequence("Ctrl+N"))
        self.shortcut_new.triggered.connect(self.new_note_requested.emit)
        self.addAction(self.shortcut_new)

        # (Ctrl+,)
        self.shortcut_settings = QAction("Settings", self)
        self.shortcut_settings.setShortcut(QKeySequence("Ctrl+,"))
        self.shortcut_settings.triggered.connect(self.settings_requested.emit)
        self.addAction(self.shortcut_settings)

        # (Ctrl+W)
        self.shortcut_hide = QAction("Hide Note", self)
        self.shortcut_hide.setShortcut(QKeySequence("Ctrl+W"))
        self.shortcut_hide.triggered.connect(lambda: self.hide_note_requested.emit(self.note_id))
        self.addAction(self.shortcut_hide)

        # (Ctrl+Shift+W)
        self.shortcut_hide_all = QAction("Hide All", self)
        self.shortcut_hide_all.setShortcut(QKeySequence("Ctrl+Shift+W"))
        self.shortcut_hide_all.triggered.connect(self.hide_all_requested.emit)
        self.addAction(self.shortcut_hide_all)

        # (Ctrl+Q)
        self.shortcut_quit = QAction("Quit", self)
        self.shortcut_quit.setShortcut(QKeySequence("Ctrl+Q"))
        self.shortcut_quit.triggered.connect(self.quit_requested.emit)
        self.addAction(self.shortcut_quit)



import sys
from PyQt6.QtWidgets import QApplication
from ui.note_window import NoteWindow
from ui.tray_icon import TrayIcon
from models.settings import SettingsManager
from ui.settings_dialog import SettingsDialog

class WindowManager:
    def __init__(self):
        self.settings = SettingsManager()
        self.notes = {}
        self.tray = TrayIcon()
        
        self.tray.action_new.triggered.connect(self.create_note)
        self.tray.action_show_hide.triggered.connect(self.toggle_notes)
        self.tray.action_settings.triggered.connect(self.open_settings)
        self.tray.action_exit.triggered.connect(QApplication.quit)
        
        # Carga las notas existentes
        self.load_notes()
        
        # Si no existen notas, crea una
        if not self.notes:
            self.create_note()

    def open_settings(self):
        self.settings_dialog = SettingsDialog(self.settings)
        self.settings_dialog.opacity_slider.valueChanged.connect(self.refresh_notes)
        self.settings_dialog.theme_combo.currentTextChanged.connect(self.refresh_notes)
        self.settings_dialog.exec()
        self.refresh_notes()

    def refresh_notes(self):
        for note in self.notes.values():
            note.apply_settings(self.settings)

    def load_notes(self):
        saved_notes = self.settings.get("notes", [])
        for note_data in saved_notes:
            self._spawn_note(
                note_id=note_data.get("id"),
                content=note_data.get("content", ""),
                x=note_data.get("x", 100),
                y=note_data.get("y", 100),
                w=note_data.get("w", 300),
                h=note_data.get("h", 200)
            )

    def create_note(self):
        self._spawn_note()

    def _spawn_note(self, note_id=None, content="", x=100, y=100, w=300, h=200):
        note = NoteWindow(note_id, content, x, y, w, h)
        note.apply_settings(self.settings)
        note.show()
        self.notes[note.note_id] = note
        
        note.content_changed.connect(self.on_note_content_changed)
        note.geometry_changed.connect(self.on_note_geometry_changed)
        note.focus_lost.connect(self.on_note_focus_lost)
        
        # Conecta las acciones
        note.new_note_requested.connect(self.create_note)
        note.settings_requested.connect(self.open_settings)
        note.hide_note_requested.connect(self.hide_note)
        note.hide_all_requested.connect(self.hide_all_notes)
        note.delete_requested.connect(lambda: self.delete_note(note.note_id))
        note.quit_requested.connect(QApplication.quit)
        
        if not note_id: 
            self.save_notes_to_settings()

    def delete_note(self, note_id):
        if note_id in self.notes:
            note = self.notes.pop(note_id)
            note.close()
            self.save_notes_to_settings()

    def hide_note(self, note_id):
        if note_id in self.notes:
            self.notes[note_id].hide()

    def hide_all_notes(self):
        for note in self.notes.values():
            note.hide()

    def on_note_content_changed(self, note_id, content):
        self.save_notes_to_settings()

    def on_note_geometry_changed(self, note_id, x, y, w, h):
        self.save_notes_to_settings()

    def on_note_focus_lost(self, note_id):
        self.save_notes_to_settings()

    def save_notes_to_settings(self):
        notes_data = []
        for note in self.notes.values():
            notes_data.append({
                "id": note.note_id,
                "content": note.text_edit.toPlainText(),
                "x": note.x(),
                "y": note.y(),
                "w": note.width(),
                "h": note.height()
            })
        self.settings.set("notes", notes_data)

    def toggle_notes(self):
        any_visible = any(note.isVisible() for note in self.notes.values())
        
        for note in self.notes.values():
            if any_visible:
                note.hide()
            else:
                note.show()

def main():
    app = QApplication(sys.argv)
    
    app.setQuitOnLastWindowClosed(False)
    
    manager = WindowManager()
    
    sys.exit(app.exec())

if __name__ == "__main__":
    main()

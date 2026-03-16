from abc import ABC, abstractmethod 


# --- Receiver: Editor ---
class Editor:
    def __init__(self):
        self.clipboard = ""
        self.text = ""
        self.cursor = 0

    def copy(self, start, end):
        self.clipboard = self.text[start:end]
        print(f"[Copy] Seçilen: '{self.clipboard}'")

    def paste(self):
        before = self.text[:self.cursor]
        after = self.text[self.cursor:]
        self.text = before + self.clipboard + after
        print(f"[Paste] '{self.clipboard}' eklendi.")

    def set_text(self, text):
        self.text = text

    def move_cursor(self, position):
        self.cursor = position


# --- Command arayüzü ---
class Command(ABC):
    def __init__(self, editor: Editor):
        self.editor = editor

    @abstractmethod
    def execute(self):
        pass

    def undo(self):
        pass  # Opsiyonel, bazı komutlar undo desteklemez


# --- Command geçmişi (Undo/Redo yönetimi) ---
class CommandHistory:
    def __init__(self):
        self.undo_stack = [] #geri alınabilen komutlar
        self.redo_stack = [] #tekrar uygulanabilir komutlar

    def execute_command(self, command):
        command.execute()
        self.undo_stack.append(command)
        self.redo_stack.clear()  # yeni komut geldiğinde redo iptal olur

    def undo(self):
        if self.undo_stack:
            command = self.undo_stack.pop()
            command.undo()
            self.redo_stack.append(command)
        else:
            print("[Undo] Geri alınacak işlem yok.")

    def redo(self):
        if self.redo_stack:
            command = self.redo_stack.pop()
            command.execute()
            self.undo_stack.append(command)
        else:
            print("[Redo] İleri alınacak işlem yok.")


# --- Concrete Commands ---
class CopyCommand(Command):
    def __init__(self, editor, start, end):
        super().__init__(editor)
        self.start = start
        self.end = end

    def execute(self):
        self.editor.copy(self.start, self.end)#,(8,13)


class PasteCommand(Command):
    def __init__(self, editor):
        super().__init__(editor)
        self.prev_text = ""
        self.prev_cursor = 0

    def execute(self):
        self.prev_text = self.editor.text
        self.prev_cursor = self.editor.cursor
        self.editor.paste()

    def undo(self):
        self.editor.text = self.prev_text
        self.editor.cursor = self.prev_cursor
        print("[Undo] Yapıştırma geri alındı.")


# --- Ana Uygulama ---
if __name__ == "__main__":
    editor = Editor()
    editor.set_text("Merhaba Dünya")
    editor.move_cursor(13)  # cursor metnin sonuna

    history = CommandHistory()

    # Copy "Dünya"
    history.execute_command(CopyCommand(editor, 8, 13))

    # Paste
    history.execute_command(PasteCommand(editor))

    print("Metin:", editor.text)

    # Undo paste
    history.undo()
    print("Metin (undo):", editor.text)

    # Redo paste
    history.redo()
    print("Metin (redo):", editor.text)





#    | Adım | editor.text        | clipboard | undo\_stack              | redo\_stack |
#| ---- | ------------------ | --------- | ------------------------ | ----------- |
#| 1    | Merhaba Dünya      |           |                          |             |
#| 2    | Merhaba Dünya      | "Dünya"   | \[CopyCommand]           |             |
#| 3    | Merhaba DünyaDünya | "Dünya"   | \[CopyCommand, PasteCmd] |             |
#| 4    | Merhaba Dünya      | "Dünya"   | \[CopyCommand]           | \[PasteCmd] |
#| 5    | Merhaba DünyaDünya | "Dünya"   | \[CopyCommand, PasteCmd] | \[]         |

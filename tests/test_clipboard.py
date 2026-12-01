import unittest
from unittest.mock import patch

import main


class FakeEditor:
    def __init__(self, text="", selection=None):
        self.text = text
        self.selection = selection

    def get(self, start, end):
        if start == "sel.first":
            if self.selection is None:
                raise main.tk.TclError("no selection")
            return self.selection
        return self.text

    def delete(self, start, end):
        self.text = ""


class FakeRoot:
    def __init__(self, clipboard=None):
        self.clipboard = clipboard

    def clipboard_clear(self):
        self.clipboard = None

    def clipboard_append(self, text):
        self.clipboard = text

    def clipboard_get(self):
        if self.clipboard is None:
            raise main.tk.TclError("clipboard is empty")
        return self.clipboard

    def update(self):
        pass

    def after(self, *_args):
        pass


class FakeStatus:
    def config(self, **kwargs):
        self.text = kwargs["text"]


def make_app(text="", clipboard=None, selection=None):
    app = object.__new__(main.RAMClipboard)
    app.root = FakeRoot(clipboard)
    app.memory = ""
    app.last_activity = 0
    app.timeout = 60
    app.closed = False
    app.clipboard_text = None
    app.editor = FakeEditor(text, selection)
    app.status = FakeStatus()
    return app


class ClipboardTests(unittest.TestCase):
    def test_save_copies_full_text_to_system_clipboard(self):
        app = make_app("text for another app")

        with patch.object(main.time, "time", return_value=10):
            app.save()

        self.assertEqual(app.memory, "text for another app")
        self.assertEqual(app.root.clipboard, "text for another app")

    def test_control_c_copies_selected_text(self):
        app = make_app("full text", selection="selected text")

        result = app.copy_selection()

        self.assertEqual(result, "break")
        self.assertEqual(app.root.clipboard, "selected text")

    def test_clear_removes_our_clipboard_text(self):
        app = make_app("sensitive text", clipboard="sensitive text")
        app.clipboard_text = "sensitive text"

        app.clear()

        self.assertIsNone(app.root.clipboard)
        self.assertEqual(app.editor.text, "")
        self.assertEqual(app.memory, "")

    def test_timeout_clears_copied_text(self):
        app = make_app("sensitive text", clipboard="sensitive text")
        app.memory = "sensitive text"
        app.clipboard_text = "sensitive text"

        with patch.object(main.time, "time", return_value=61):
            app.check_timeout()

        self.assertEqual(app.root.clipboard, None)
        self.assertEqual(app.memory, "")

    def test_clear_preserves_clipboard_content_from_another_app(self):
        app = make_app("our text", clipboard="other app's text")
        app.clipboard_text = "our text"

        app.clear()

        self.assertEqual(app.root.clipboard, "other app's text")


if __name__ == "__main__":
    unittest.main()

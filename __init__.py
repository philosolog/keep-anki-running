"""Keep Anki running when Command-W is pressed in its main window."""

from aqt import mw
from aqt.qt import QApplication, QKeySequence, QShortcut, Qt
from aqt.utils import is_mac

if is_mac and mw is not None:
    def minimize_main_window() -> None:
        window = QApplication.activeWindow()
        if window is mw:
            if mw.col is not None:
                mw.showMinimized()
        elif window is not None:
            # Qt also fires this shortcut in tool windows owned by mw, which
            # hides the key from Anki's own Command-W handling.
            window.close()

    # Window scope leaves Browse, Add Cards, and other dialogs alone.
    _close_shortcut = QShortcut(QKeySequence.StandardKey.Close, mw)
    _close_shortcut.setContext(Qt.ShortcutContext.WindowShortcut)
    _close_shortcut.setAutoRepeat(False)
    _close_shortcut.activated.connect(minimize_main_window)

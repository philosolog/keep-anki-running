"""Keep Anki running when Command-W is pressed in its main window."""

from aqt import mw
from aqt.qt import QApplication, QKeySequence, QShortcut, Qt
from aqt.utils import is_mac

if is_mac and mw is not None:
    def minimize_main_window() -> None:
        if QApplication.activeWindow() is mw and mw.col is not None:
            mw.showMinimized()

    # Window scope leaves Browse, Add Cards, and other dialogs alone.
    _close_shortcut = QShortcut(QKeySequence.StandardKey.Close, mw)
    _close_shortcut.setContext(Qt.ShortcutContext.WindowShortcut)
    _close_shortcut.setAutoRepeat(False)
    _close_shortcut.activated.connect(minimize_main_window)

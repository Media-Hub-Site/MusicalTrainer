import os
import sys
from PyQt6.QtWidgets import QApplication
from ui.main_window import MusicalTrainerWindow
from core.updater import schedule_update_check


def main() -> None:
    lang = os.environ.get("MEDIAHUB_APP_LANG", "es")
    for arg in sys.argv[1:]:
        if arg.startswith("--lang="):
            lang = arg.split("=", 1)[1].strip() or "es"

    app = QApplication(sys.argv)
    window = MusicalTrainerWindow(lang=lang)
    window.show()
    schedule_update_check(window)
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

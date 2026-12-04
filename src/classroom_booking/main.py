import sys
from classroom_booking import calculate_booking_cost
from PySide6.QtWidgets import QApplication, QMainWindow, QMessageBox
from src.classroom_booking import ui_main_window

def main() -> None:

    app = QApplication(sys.argv)

    window = QMainWindow()
    ui = ui_main_window.Ui_MainWindow()
    ui.setupUi(window)
    def show_succes_message():
        QMessageBox.information(
            window,
            "Заявка отправлена",
            "Заявка успешно отправлена."
        )
    ui.pushButton_submit.clicked.connect(show_succes_message)

    window.show()

    sys.exit(app.exec())

if __name__ == "__main__":
    main()

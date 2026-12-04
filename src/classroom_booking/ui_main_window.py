# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_window.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QLabel,
    QLineEdit, QMainWindow, QMenuBar, QPushButton,
    QSizePolicy, QSpacerItem, QSpinBox, QStatusBar,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setMinimumSize(QSize(620, 520))
        MainWindow.setStyleSheet(u"\n"
"QMainWindow { background-color: #f3f6fb; }\n"
"QWidget#centralwidget { background-color: #f3f6fb; }\n"
"QFrame#cardFrame { background-color: white; border: 1px solid #dce4ef; border-radius: 14px; }\n"
"QLabel#label_title { color: #172b4d; font-size: 24px; font-weight: 700; }\n"
"QLabel#label_subtitle { color: #64748b; font-size: 12px; }\n"
"QLabel.formLabel { color: #334155; font-size: 13px; font-weight: 600; }\n"
"QLineEdit, QComboBox, QSpinBox { background: #ffffff; border: 1px solid #cbd5e1; border-radius: 7px; padding: 9px; min-height: 22px; color: #172b4d; }\n"
"QLineEdit:focus, QComboBox:focus, QSpinBox:focus { border: 1px solid #3978d6; }\n"
"QPushButton#pushButton_submit { background-color: #2563eb; color: white; border: none; border-radius: 8px; padding: 12px; font-size: 14px; font-weight: 600; }\n"
"QPushButton#pushButton_submit:hover { background-color: #1d4ed8; }\n"
"QLabel#label_result { background: #eff6ff; color: #1e3a8a; border: 1px solid #bfdbfe; border-radius: 8px; padding: 12px; }\n"
" "
                        "  ")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_root = QVBoxLayout(self.centralwidget)
        self.verticalLayout_root.setSpacing(16)
        self.verticalLayout_root.setObjectName(u"verticalLayout_root")
        self.verticalLayout_root.setContentsMargins(28, 24, 28, 24)
        self.label_title = QLabel(self.centralwidget)
        self.label_title.setObjectName(u"label_title")
        self.label_title.setAlignment(Qt.AlignCenter)

        self.verticalLayout_root.addWidget(self.label_title)

        self.label_subtitle = QLabel(self.centralwidget)
        self.label_subtitle.setObjectName(u"label_subtitle")
        self.label_subtitle.setAlignment(Qt.AlignCenter)
        self.label_subtitle.setWordWrap(True)

        self.verticalLayout_root.addWidget(self.label_subtitle)

        self.cardFrame = QFrame(self.centralwidget)
        self.cardFrame.setObjectName(u"cardFrame")
        self.cardFrame.setFrameShape(QFrame.StyledPanel)
        self.cardFrame.setFrameShadow(QFrame.Raised)
        self.verticalLayout_card = QVBoxLayout(self.cardFrame)
        self.verticalLayout_card.setSpacing(12)
        self.verticalLayout_card.setObjectName(u"verticalLayout_card")
        self.verticalLayout_card.setContentsMargins(24, 24, 24, 24)
        self.label_name = QLabel(self.cardFrame)
        self.label_name.setObjectName(u"label_name")
        self.label_name.setStyleSheet(u"font-weight: 600; color: #334155;")

        self.verticalLayout_card.addWidget(self.label_name)

        self.lineEdit_teacher = QLineEdit(self.cardFrame)
        self.lineEdit_teacher.setObjectName(u"lineEdit_teacher")
        self.lineEdit_teacher.setClearButtonEnabled(True)

        self.verticalLayout_card.addWidget(self.lineEdit_teacher)

        self.label_room = QLabel(self.cardFrame)
        self.label_room.setObjectName(u"label_room")
        self.label_room.setStyleSheet(u"font-weight: 600; color: #334155;")

        self.verticalLayout_card.addWidget(self.label_room)

        self.comboBox_room = QComboBox(self.cardFrame)
        self.comboBox_room.addItem("")
        self.comboBox_room.addItem("")
        self.comboBox_room.addItem("")
        self.comboBox_room.addItem("")
        self.comboBox_room.addItem("")
        self.comboBox_room.addItem("")
        self.comboBox_room.addItem("")
        self.comboBox_room.setObjectName(u"comboBox_room")

        self.verticalLayout_card.addWidget(self.comboBox_room)

        self.label_lesson = QLabel(self.cardFrame)
        self.label_lesson.setObjectName(u"label_lesson")
        self.label_lesson.setStyleSheet(u"font-weight: 600; color: #334155;")

        self.verticalLayout_card.addWidget(self.label_lesson)

        self.spinBox_lesson = QSpinBox(self.cardFrame)
        self.spinBox_lesson.setObjectName(u"spinBox_lesson")
        self.spinBox_lesson.setMinimum(1)
        self.spinBox_lesson.setMaximum(8)
        self.spinBox_lesson.setValue(3)

        self.verticalLayout_card.addWidget(self.spinBox_lesson)

        self.pushButton_submit = QPushButton(self.cardFrame)
        self.pushButton_submit.setObjectName(u"pushButton_submit")
        self.pushButton_submit.setMinimumHeight(44)
        self.pushButton_submit.setCursor(QCursor(Qt.CursorShape.PointingHandCursor))

        self.verticalLayout_card.addWidget(self.pushButton_submit)

        self.label_result = QLabel(self.cardFrame)
        self.label_result.setObjectName(u"label_result")
        self.label_result.setWordWrap(True)
        self.label_result.setMinimumHeight(58)

        self.verticalLayout_card.addWidget(self.label_result)


        self.verticalLayout_root.addWidget(self.cardFrame)

        self.verticalSpacer = QSpacerItem(20, 20, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout_root.addItem(self.verticalSpacer)

        self.label_footer = QLabel(self.centralwidget)
        self.label_footer.setObjectName(u"label_footer")
        self.label_footer.setAlignment(Qt.AlignCenter)
        self.label_footer.setStyleSheet(u"color: #94a3b8; font-size: 11px;")

        self.verticalLayout_root.addWidget(self.label_footer)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 620, 22))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"\u0411\u0440\u043e\u043d\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u0430\u0443\u0434\u0438\u0442\u043e\u0440\u0438\u0439", None))
        self.label_title.setText(QCoreApplication.translate("MainWindow", u"\u0411\u0440\u043e\u043d\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435 \u043a\u043e\u043c\u043f\u044c\u044e\u0442\u0435\u0440\u043d\u044b\u0445 \u0430\u0443\u0434\u0438\u0442\u043e\u0440\u0438\u0439", None))
        self.label_subtitle.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0430\u043f\u043e\u043b\u043d\u0438\u0442\u0435 \u0434\u0430\u043d\u043d\u044b\u0435 \u043f\u0440\u0435\u043f\u043e\u0434\u0430\u0432\u0430\u0442\u0435\u043b\u044f \u0438 \u043e\u0442\u043f\u0440\u0430\u0432\u044c\u0442\u0435 \u0437\u0430\u044f\u0432\u043a\u0443 \u043d\u0430 \u0431\u0440\u043e\u043d\u0438\u0440\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.label_name.setText(QCoreApplication.translate("MainWindow", u"\u0418\u043c\u044f \u043f\u0440\u0435\u043f\u043e\u0434\u0430\u0432\u0430\u0442\u0435\u043b\u044f", None))
        self.lineEdit_teacher.setPlaceholderText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u043f\u0440\u0438\u043c\u0435\u0440, \u0418\u0432\u0430\u043d\u043e\u0432 \u0418\u0432\u0430\u043d \u0418\u0432\u0430\u043d\u043e\u0432\u0438\u0447", None))
        self.label_room.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0443\u0434\u0438\u0442\u043e\u0440\u0438\u044f", None))
        self.comboBox_room.setItemText(0, QCoreApplication.translate("MainWindow", u"301", None))
        self.comboBox_room.setItemText(1, QCoreApplication.translate("MainWindow", u"302", None))
        self.comboBox_room.setItemText(2, QCoreApplication.translate("MainWindow", u"303", None))
        self.comboBox_room.setItemText(3, QCoreApplication.translate("MainWindow", u"304", None))
        self.comboBox_room.setItemText(4, QCoreApplication.translate("MainWindow", u"305", None))
        self.comboBox_room.setItemText(5, QCoreApplication.translate("MainWindow", u"306", None))
        self.comboBox_room.setItemText(6, QCoreApplication.translate("MainWindow", u"307", None))

        self.label_lesson.setText(QCoreApplication.translate("MainWindow", u"\u041d\u043e\u043c\u0435\u0440 \u043f\u0430\u0440\u044b (\u043e\u0442 1 \u0434\u043e 8)", None))
        self.pushButton_submit.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0442\u043f\u0440\u0430\u0432\u0438\u0442\u044c \u0437\u0430\u044f\u0432\u043a\u0443", None))
        self.label_result.setText(QCoreApplication.translate("MainWindow", u"\u0417\u0434\u0435\u0441\u044c \u043f\u043e\u044f\u0432\u0438\u0442\u0441\u044f \u0440\u0435\u0437\u0443\u043b\u044c\u0442\u0430\u0442 \u043e\u0442\u043f\u0440\u0430\u0432\u043a\u0438 \u0437\u0430\u044f\u0432\u043a\u0438", None))
        self.label_footer.setText(QCoreApplication.translate("MainWindow", u"\u0423\u0447\u0435\u0431\u043d\u044b\u0439 \u043f\u0440\u043e\u0435\u043a\u0442 \u2022 \u0412\u0430\u0440\u0438\u0430\u043d\u0442 3", None))
    # retranslateUi


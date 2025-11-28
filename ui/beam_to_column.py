# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'beam_to_column.ui'
##
## Created by: Qt User Interface Compiler version 6.8.2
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
from PySide6.QtWidgets import (QApplication, QGroupBox, QHBoxLayout, QLabel,
    QPushButton, QSizePolicy, QTextEdit, QVBoxLayout,
    QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(350, 380)
        Form.setMinimumSize(QSize(350, 380))
        Form.setMaximumSize(QSize(350, 400))
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setGeometry(QRect(9, 31, 320, 320))
        self.groupBox.setMaximumSize(QSize(320, 320))
        self.layoutWidget = QWidget(self.groupBox)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(11, 32, 301, 278))
        self.verticalLayout_2 = QVBoxLayout(self.layoutWidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pushButton_choice = QPushButton(self.layoutWidget)
        self.pushButton_choice.setObjectName(u"pushButton_choice")

        self.horizontalLayout.addWidget(self.pushButton_choice)

        self.label_choice = QLabel(self.layoutWidget)
        self.label_choice.setObjectName(u"label_choice")

        self.horizontalLayout.addWidget(self.label_choice)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.textEdit = QTextEdit(self.layoutWidget)
        self.textEdit.setObjectName(u"textEdit")

        self.verticalLayout_2.addWidget(self.textEdit)

        self.pushButton_choiceallign = QPushButton(self.layoutWidget)
        self.pushButton_choiceallign.setObjectName(u"pushButton_choiceallign")

        self.verticalLayout_2.addWidget(self.pushButton_choiceallign)

        self.label_result_1 = QLabel(self.layoutWidget)
        self.label_result_1.setObjectName(u"label_result_1")

        self.verticalLayout_2.addWidget(self.label_result_1)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u044a\u0435\u043a\u0442\u043e\u0432 \u043c\u043e\u0434\u0435\u043b\u0438 \u041a- \u0438\u043b\u0438 \u041a", None))
        self.pushButton_choice.setText(QCoreApplication.translate("Form", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442\u044b", None))
        self.label_choice.setText(QCoreApplication.translate("Form", u"\u041e\u0431\u044a\u0435\u043a\u0442\u044b \u043d\u0435 \u0432\u044b\u0431\u0440\u0430\u043d\u044b", None))
        self.pushButton_choiceallign.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u0435\u043e\u0431\u0440\u0430\u0437\u043e\u0432\u0430\u0442\u044c", None))
        self.label_result_1.setText("")
    # retranslateUi


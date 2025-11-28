# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'coord_round.ui'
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
        Form.resize(350, 500)
        Form.setMinimumSize(QSize(350, 450))
        Form.setMaximumSize(QSize(350, 500))
        self.verticalLayout_3 = QVBoxLayout(Form)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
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


        self.verticalLayout_3.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(Form)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setMaximumSize(QSize(320, 90))
        self.layoutWidget1 = QWidget(self.groupBox_2)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(10, 30, 301, 48))
        self.verticalLayout = QVBoxLayout(self.layoutWidget1)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.pushButton_allign = QPushButton(self.layoutWidget1)
        self.pushButton_allign.setObjectName(u"pushButton_allign")

        self.verticalLayout.addWidget(self.pushButton_allign)

        self.label_result_2 = QLabel(self.layoutWidget1)
        self.label_result_2.setObjectName(u"label_result_2")

        self.verticalLayout.addWidget(self.label_result_2)


        self.verticalLayout_3.addWidget(self.groupBox_2)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u0412\u044b\u0431\u043e\u0440 \u043e\u0431\u044a\u0435\u043a\u0442\u043e\u0432 \u043c\u043e\u0434\u0435\u043b\u0438", None))
        self.pushButton_choice.setText(QCoreApplication.translate("Form", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442\u044b", None))
        self.label_choice.setText(QCoreApplication.translate("Form", u"\u041e\u0431\u044a\u0435\u043a\u0442\u044b \u043d\u0435 \u0432\u044b\u0431\u0440\u0430\u043d\u044b", None))
        self.pushButton_choiceallign.setText(QCoreApplication.translate("Form", u"\u0412\u044b\u0440\u043e\u0432\u043d\u044f\u0442\u044c \u043f\u0440\u0438\u0432\u044f\u0437\u043a\u0438 \u0434\u043b\u044f \u0432\u044b\u0431\u0440\u0430\u043d\u043d\u044b\u0445 \u043e\u0431\u044a\u0435\u043a\u0442\u043e\u0432", None))
        self.label_result_1.setText("")
        self.groupBox_2.setTitle(QCoreApplication.translate("Form", u"\u0414\u043b\u044f \u0432\u0441\u0435\u0445 \u043e\u0431\u044a\u0435\u043a\u0442\u043e\u0432 \u043c\u043e\u0434\u0435\u043b\u0438", None))
        self.pushButton_allign.setText(QCoreApplication.translate("Form", u"\u0412\u044b\u0440\u043e\u0432\u043d\u044f\u0442\u044c \u043f\u0440\u0438\u0432\u044f\u0437\u043a\u0438 \u0434\u043b\u044f \u0432\u0441\u0435\u0445 \u043e\u0431\u044a\u0435\u043a\u0442\u043e\u0432", None))
        self.label_result_2.setText("")
    # retranslateUi


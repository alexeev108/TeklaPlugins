# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'pile_numerator.ui'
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
    QPushButton, QRadioButton, QSizePolicy, QSpinBox,
    QTextEdit, QVBoxLayout, QWidget)

class Ui_Form(object):
    def setupUi(self, Form):
        if not Form.objectName():
            Form.setObjectName(u"Form")
        Form.resize(350, 650)
        Form.setMinimumSize(QSize(350, 600))
        Form.setMaximumSize(QSize(350, 650))
        self.verticalLayout_4 = QVBoxLayout(Form)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.groupBox_2 = QGroupBox(Form)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setMaximumSize(QSize(320, 120))
        self.widget = QWidget(self.groupBox_2)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 30, 301, 79))
        self.verticalLayout_3 = QVBoxLayout(self.widget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_all = QLabel(self.widget)
        self.label_all.setObjectName(u"label_all")

        self.horizontalLayout_3.addWidget(self.label_all)

        self.spinBox_2 = QSpinBox(self.widget)
        self.spinBox_2.setObjectName(u"spinBox_2")
        self.spinBox_2.setMinimum(1)
        self.spinBox_2.setMaximum(1000)
        self.spinBox_2.setValue(1)

        self.horizontalLayout_3.addWidget(self.spinBox_2)


        self.verticalLayout_3.addLayout(self.horizontalLayout_3)

        self.pushButton_allign = QPushButton(self.widget)
        self.pushButton_allign.setObjectName(u"pushButton_allign")

        self.verticalLayout_3.addWidget(self.pushButton_allign)

        self.label_result_2 = QLabel(self.widget)
        self.label_result_2.setObjectName(u"label_result_2")

        self.verticalLayout_3.addWidget(self.label_result_2)


        self.verticalLayout_4.addWidget(self.groupBox_2)

        self.groupBox = QGroupBox(Form)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMinimumSize(QSize(0, 300))
        self.groupBox.setMaximumSize(QSize(320, 300))
        self.widget1 = QWidget(self.groupBox)
        self.widget1.setObjectName(u"widget1")
        self.widget1.setGeometry(QRect(10, 34, 301, 251))
        self.verticalLayout_2 = QVBoxLayout(self.widget1)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.pushButton_choice = QPushButton(self.widget1)
        self.pushButton_choice.setObjectName(u"pushButton_choice")

        self.horizontalLayout.addWidget(self.pushButton_choice)

        self.label_choice = QLabel(self.widget1)
        self.label_choice.setObjectName(u"label_choice")

        self.horizontalLayout.addWidget(self.label_choice)


        self.verticalLayout_2.addLayout(self.horizontalLayout)

        self.textEdit = QTextEdit(self.widget1)
        self.textEdit.setObjectName(u"textEdit")
        self.textEdit.setReadOnly(True)

        self.verticalLayout_2.addWidget(self.textEdit)

        self.radioButton_oldnum = QRadioButton(self.widget1)
        self.radioButton_oldnum.setObjectName(u"radioButton_oldnum")

        self.verticalLayout_2.addWidget(self.radioButton_oldnum)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.radioButton_newnum = QRadioButton(self.widget1)
        self.radioButton_newnum.setObjectName(u"radioButton_newnum")

        self.horizontalLayout_2.addWidget(self.radioButton_newnum)

        self.spinBox = QSpinBox(self.widget1)
        self.spinBox.setObjectName(u"spinBox")
        self.spinBox.setMinimum(1)
        self.spinBox.setMaximum(1000)
        self.spinBox.setValue(1)

        self.horizontalLayout_2.addWidget(self.spinBox)


        self.verticalLayout_2.addLayout(self.horizontalLayout_2)

        self.pushButton_choiceallign = QPushButton(self.widget1)
        self.pushButton_choiceallign.setObjectName(u"pushButton_choiceallign")

        self.verticalLayout_2.addWidget(self.pushButton_choiceallign)

        self.label_result_1 = QLabel(self.widget1)
        self.label_result_1.setObjectName(u"label_result_1")

        self.verticalLayout_2.addWidget(self.label_result_1)


        self.verticalLayout_4.addWidget(self.groupBox)

        self.groupBox_3 = QGroupBox(Form)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.groupBox_3.setMaximumSize(QSize(320, 150))
        self.widget2 = QWidget(self.groupBox_3)
        self.widget2.setObjectName(u"widget2")
        self.widget2.setGeometry(QRect(8, 30, 301, 111))
        self.verticalLayout = QVBoxLayout(self.widget2)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_4 = QHBoxLayout()
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.pushButton_choice_2 = QPushButton(self.widget2)
        self.pushButton_choice_2.setObjectName(u"pushButton_choice_2")

        self.horizontalLayout_4.addWidget(self.pushButton_choice_2)

        self.label_choice_2 = QLabel(self.widget2)
        self.label_choice_2.setObjectName(u"label_choice_2")

        self.horizontalLayout_4.addWidget(self.label_choice_2)


        self.verticalLayout.addLayout(self.horizontalLayout_4)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.label_3 = QLabel(self.widget2)
        self.label_3.setObjectName(u"label_3")

        self.horizontalLayout_5.addWidget(self.label_3)

        self.spinBox_3 = QSpinBox(self.widget2)
        self.spinBox_3.setObjectName(u"spinBox_3")
        self.spinBox_3.setMinimum(1)
        self.spinBox_3.setMaximum(1000)
        self.spinBox_3.setValue(1)

        self.horizontalLayout_5.addWidget(self.spinBox_3)


        self.verticalLayout.addLayout(self.horizontalLayout_5)

        self.pushButton_new = QPushButton(self.widget2)
        self.pushButton_new.setObjectName(u"pushButton_new")

        self.verticalLayout.addWidget(self.pushButton_new)

        self.label_result_3 = QLabel(self.widget2)
        self.label_result_3.setObjectName(u"label_result_3")

        self.verticalLayout.addWidget(self.label_result_3)


        self.verticalLayout_4.addWidget(self.groupBox_3)


        self.retranslateUi(Form)

        QMetaObject.connectSlotsByName(Form)
    # setupUi

    def retranslateUi(self, Form):
        Form.setWindowTitle(QCoreApplication.translate("Form", u"Form", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("Form", u"\u0414\u043b\u044f \u0432\u0441\u0435\u0445 \u0441\u0432\u0430\u0439 \u043c\u043e\u0434\u0435\u043b\u0438", None))
        self.label_all.setText(QCoreApplication.translate("Form", u"\u0417\u0430\u0434\u0430\u0442\u044c \u043d\u0430\u0447\u0430\u043b\u044c\u043d\u043e\u0435 \u0437\u043d\u0430\u0447\u0435\u043d\u0438\u0435", None))
        self.pushButton_allign.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u043e\u043d\u0443\u043c\u0435\u0440\u043e\u0432\u0430\u0442\u044c \u0432\u0441\u0435 \u0441\u0432\u0430\u0438 \u043c\u043e\u0434\u0435\u043b\u0438", None))
        self.label_result_2.setText("")
        self.groupBox.setTitle(QCoreApplication.translate("Form", u"\u0412\u044b\u0431\u043e\u0440 \u0441\u0432\u0430\u0439", None))
        self.pushButton_choice.setText(QCoreApplication.translate("Form", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442\u044b", None))
        self.label_choice.setText(QCoreApplication.translate("Form", u"\u041e\u0431\u044a\u0435\u043a\u0442\u044b \u043d\u0435 \u0432\u044b\u0431\u0440\u0430\u043d\u044b", None))
        self.radioButton_oldnum.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u043e\u0434\u043e\u043b\u0436\u0438\u0442\u044c \u0438\u043c\u0435\u044e\u0449\u0443\u044e\u0441\u044f \u043d\u0443\u043c\u0435\u0440\u0430\u0446\u0438\u044e", None))
        self.radioButton_newnum.setText(QCoreApplication.translate("Form", u"\u0417\u0430\u0434\u0430\u0442\u044c \u043d\u0430\u0447\u0430\u043b\u044c\u043d\u043e\u0435 \u0437\u043d\u0430\u0447\u0435\u043d\u0438\u0435", None))
        self.pushButton_choiceallign.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u043e\u043d\u0443\u043c\u0435\u0440\u043e\u0432\u0430\u0442\u044c \u0432\u044b\u0431\u0440\u0430\u043d\u043d\u044b\u0435 \u0441\u0432\u0430\u0438", None))
        self.label_result_1.setText("")
        self.groupBox_3.setTitle(QCoreApplication.translate("Form", u"\u0418\u0437\u043c\u0435\u043d\u0438\u0442\u044c \u043d\u0443\u043c\u0435\u0440\u0430\u0446\u0438\u044e \u0441\u0432\u0430\u0438", None))
        self.pushButton_choice_2.setText(QCoreApplication.translate("Form", u"\u0412\u044b\u0431\u0440\u0430\u0442\u044c \u043e\u0431\u044a\u0435\u043a\u0442", None))
        self.label_choice_2.setText(QCoreApplication.translate("Form", u"\u041e\u0431\u044a\u0435\u043a\u0442 \u043d\u0435 \u0432\u044b\u0431\u0440\u0430\u043d", None))
        self.label_3.setText(QCoreApplication.translate("Form", u"\u0417\u0430\u0434\u0430\u0442\u044c \u043d\u043e\u0432\u044b\u0439 \u043d\u043e\u043c\u0435\u0440", None))
        self.pushButton_new.setText(QCoreApplication.translate("Form", u"\u041f\u0440\u0438\u043c\u0435\u043d\u0438\u0442\u044c \u0438\u0437\u043c\u0435\u043d\u0435\u043d\u0438\u0435 \u043d\u043e\u043c\u0435\u0440\u0430", None))
        self.label_result_3.setText("")
    # retranslateUi


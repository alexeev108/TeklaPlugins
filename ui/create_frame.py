# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'create_frame.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFormLayout, QGroupBox,
    QHBoxLayout, QLabel, QLineEdit, QPushButton,
    QSizePolicy, QVBoxLayout, QWidget)

class Ui_Create_Frame(object):
    def setupUi(self, Create_Frame):
        if not Create_Frame.objectName():
            Create_Frame.setObjectName(u"Create_Frame")
        Create_Frame.resize(500, 500)
        Create_Frame.setMaximumSize(QSize(500, 500))
        self.verticalLayout_6 = QVBoxLayout(Create_Frame)
        self.verticalLayout_6.setObjectName(u"verticalLayout_6")
        self.groupBox = QGroupBox(Create_Frame)
        self.groupBox.setObjectName(u"groupBox")
        self.groupBox.setMinimumSize(QSize(0, 150))
        self.groupBox.setMaximumSize(QSize(1000, 150))
        self.widget = QWidget(self.groupBox)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(10, 30, 265, 102))
        self.horizontalLayout_4 = QHBoxLayout(self.widget)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_L1 = QLabel(self.widget)
        self.label_L1.setObjectName(u"label_L1")

        self.horizontalLayout.addWidget(self.label_L1)

        self.lineEdit_L1 = QLineEdit(self.widget)
        self.lineEdit_L1.setObjectName(u"lineEdit_L1")

        self.horizontalLayout.addWidget(self.lineEdit_L1)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.label_H1 = QLabel(self.widget)
        self.label_H1.setObjectName(u"label_H1")

        self.horizontalLayout_2.addWidget(self.label_H1)

        self.lineEdit_H1 = QLineEdit(self.widget)
        self.lineEdit_H1.setObjectName(u"lineEdit_H1")

        self.horizontalLayout_2.addWidget(self.lineEdit_H1)


        self.verticalLayout.addLayout(self.horizontalLayout_2)

        self.horizontalLayout_3 = QHBoxLayout()
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.label_H2 = QLabel(self.widget)
        self.label_H2.setObjectName(u"label_H2")

        self.horizontalLayout_3.addWidget(self.label_H2)

        self.lineEdit_H2 = QLineEdit(self.widget)
        self.lineEdit_H2.setObjectName(u"lineEdit_H2")

        self.horizontalLayout_3.addWidget(self.lineEdit_H2)


        self.verticalLayout.addLayout(self.horizontalLayout_3)


        self.horizontalLayout_4.addLayout(self.verticalLayout)

        self.label = QLabel(self.widget)
        self.label.setObjectName(u"label")
        self.label.setMaximumSize(QSize(100, 100))
        self.label.setPixmap(QPixmap("C:/Users/alex206/Desktop/frame.png"))
        self.label.setScaledContents(True)

        self.horizontalLayout_4.addWidget(self.label)


        self.verticalLayout_6.addWidget(self.groupBox)

        self.horizontalLayout_5 = QHBoxLayout()
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.groupBox_2 = QGroupBox(Create_Frame)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.groupBox_2.setMaximumSize(QSize(500, 500))
        self.formLayout = QFormLayout(self.groupBox_2)
        self.formLayout.setObjectName(u"formLayout")
        self.verticalLayout_2 = QVBoxLayout()
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.label_RName = QLabel(self.groupBox_2)
        self.label_RName.setObjectName(u"label_RName")

        self.verticalLayout_2.addWidget(self.label_RName)

        self.label_RPofile = QLabel(self.groupBox_2)
        self.label_RPofile.setObjectName(u"label_RPofile")

        self.verticalLayout_2.addWidget(self.label_RPofile)

        self.label_RMaterial = QLabel(self.groupBox_2)
        self.label_RMaterial.setObjectName(u"label_RMaterial")

        self.verticalLayout_2.addWidget(self.label_RMaterial)

        self.label_RClass = QLabel(self.groupBox_2)
        self.label_RClass.setObjectName(u"label_RClass")

        self.verticalLayout_2.addWidget(self.label_RClass)

        self.label_RPrefix = QLabel(self.groupBox_2)
        self.label_RPrefix.setObjectName(u"label_RPrefix")

        self.verticalLayout_2.addWidget(self.label_RPrefix)

        self.label_RPosition = QLabel(self.groupBox_2)
        self.label_RPosition.setObjectName(u"label_RPosition")

        self.verticalLayout_2.addWidget(self.label_RPosition)


        self.formLayout.setLayout(0, QFormLayout.LabelRole, self.verticalLayout_2)

        self.verticalLayout_3 = QVBoxLayout()
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.lineEdit_RName = QLineEdit(self.groupBox_2)
        self.lineEdit_RName.setObjectName(u"lineEdit_RName")

        self.verticalLayout_3.addWidget(self.lineEdit_RName)

        self.lineEdit_RProfile = QLineEdit(self.groupBox_2)
        self.lineEdit_RProfile.setObjectName(u"lineEdit_RProfile")

        self.verticalLayout_3.addWidget(self.lineEdit_RProfile)

        self.lineEdit_RMaterial = QLineEdit(self.groupBox_2)
        self.lineEdit_RMaterial.setObjectName(u"lineEdit_RMaterial")

        self.verticalLayout_3.addWidget(self.lineEdit_RMaterial)

        self.lineEdit_RClass = QLineEdit(self.groupBox_2)
        self.lineEdit_RClass.setObjectName(u"lineEdit_RClass")

        self.verticalLayout_3.addWidget(self.lineEdit_RClass)

        self.lineEdit_RPrefix = QLineEdit(self.groupBox_2)
        self.lineEdit_RPrefix.setObjectName(u"lineEdit_RPrefix")

        self.verticalLayout_3.addWidget(self.lineEdit_RPrefix)

        self.comboBox_RPosition = QComboBox(self.groupBox_2)
        self.comboBox_RPosition.setObjectName(u"comboBox_RPosition")

        self.verticalLayout_3.addWidget(self.comboBox_RPosition)


        self.formLayout.setLayout(0, QFormLayout.FieldRole, self.verticalLayout_3)


        self.horizontalLayout_5.addWidget(self.groupBox_2)

        self.groupBox_3 = QGroupBox(Create_Frame)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.groupBox_3.setMaximumSize(QSize(500, 500))
        self.formLayout_2 = QFormLayout(self.groupBox_3)
        self.formLayout_2.setObjectName(u"formLayout_2")
        self.verticalLayout_4 = QVBoxLayout()
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.label_CName = QLabel(self.groupBox_3)
        self.label_CName.setObjectName(u"label_CName")

        self.verticalLayout_4.addWidget(self.label_CName)

        self.label_CPofile = QLabel(self.groupBox_3)
        self.label_CPofile.setObjectName(u"label_CPofile")

        self.verticalLayout_4.addWidget(self.label_CPofile)

        self.label_CMaterial = QLabel(self.groupBox_3)
        self.label_CMaterial.setObjectName(u"label_CMaterial")

        self.verticalLayout_4.addWidget(self.label_CMaterial)

        self.label_CClass = QLabel(self.groupBox_3)
        self.label_CClass.setObjectName(u"label_CClass")

        self.verticalLayout_4.addWidget(self.label_CClass)

        self.label_CPrefix = QLabel(self.groupBox_3)
        self.label_CPrefix.setObjectName(u"label_CPrefix")

        self.verticalLayout_4.addWidget(self.label_CPrefix)

        self.label_CPosition = QLabel(self.groupBox_3)
        self.label_CPosition.setObjectName(u"label_CPosition")

        self.verticalLayout_4.addWidget(self.label_CPosition)


        self.formLayout_2.setLayout(0, QFormLayout.LabelRole, self.verticalLayout_4)

        self.verticalLayout_5 = QVBoxLayout()
        self.verticalLayout_5.setObjectName(u"verticalLayout_5")
        self.lineEdit_CName = QLineEdit(self.groupBox_3)
        self.lineEdit_CName.setObjectName(u"lineEdit_CName")

        self.verticalLayout_5.addWidget(self.lineEdit_CName)

        self.lineEdit_CProfile = QLineEdit(self.groupBox_3)
        self.lineEdit_CProfile.setObjectName(u"lineEdit_CProfile")

        self.verticalLayout_5.addWidget(self.lineEdit_CProfile)

        self.lineEdit_CMaterial = QLineEdit(self.groupBox_3)
        self.lineEdit_CMaterial.setObjectName(u"lineEdit_CMaterial")

        self.verticalLayout_5.addWidget(self.lineEdit_CMaterial)

        self.lineEdit_CClass = QLineEdit(self.groupBox_3)
        self.lineEdit_CClass.setObjectName(u"lineEdit_CClass")

        self.verticalLayout_5.addWidget(self.lineEdit_CClass)

        self.lineEdit_CPrefix = QLineEdit(self.groupBox_3)
        self.lineEdit_CPrefix.setObjectName(u"lineEdit_CPrefix")

        self.verticalLayout_5.addWidget(self.lineEdit_CPrefix)

        self.comboBox_CPosition = QComboBox(self.groupBox_3)
        self.comboBox_CPosition.setObjectName(u"comboBox_CPosition")

        self.verticalLayout_5.addWidget(self.comboBox_CPosition)


        self.formLayout_2.setLayout(0, QFormLayout.FieldRole, self.verticalLayout_5)


        self.horizontalLayout_5.addWidget(self.groupBox_3)


        self.verticalLayout_6.addLayout(self.horizontalLayout_5)

        self.pushButton = QPushButton(Create_Frame)
        self.pushButton.setObjectName(u"pushButton")

        self.verticalLayout_6.addWidget(self.pushButton)


        self.retranslateUi(Create_Frame)

        QMetaObject.connectSlotsByName(Create_Frame)
    # setupUi

    def retranslateUi(self, Create_Frame):
        Create_Frame.setWindowTitle(QCoreApplication.translate("Create_Frame", u"Form", None))
        self.groupBox.setTitle(QCoreApplication.translate("Create_Frame", u"\u041e\u0431\u0449\u0438\u0435 \u0441\u0432\u043e\u0439\u0441\u0442\u0432\u0430", None))
        self.label_L1.setText(QCoreApplication.translate("Create_Frame", u"L1", None))
        self.label_H1.setText(QCoreApplication.translate("Create_Frame", u"H1", None))
        self.label_H2.setText(QCoreApplication.translate("Create_Frame", u"H2", None))
        self.label.setText("")
        self.groupBox_2.setTitle(QCoreApplication.translate("Create_Frame", u"\u0420\u0438\u0433\u0435\u043b\u044c", None))
        self.label_RName.setText(QCoreApplication.translate("Create_Frame", u"\u041d\u0430\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.label_RPofile.setText(QCoreApplication.translate("Create_Frame", u"\u041f\u0440\u043e\u0444\u0438\u043b\u044c", None))
        self.label_RMaterial.setText(QCoreApplication.translate("Create_Frame", u"\u041c\u0430\u0442\u0435\u0440\u0438\u0430\u043b", None))
        self.label_RClass.setText(QCoreApplication.translate("Create_Frame", u"\u041a\u043b\u0430\u0441\u0441", None))
        self.label_RPrefix.setText(QCoreApplication.translate("Create_Frame", u"\u041f\u0440\u0435\u0444\u0438\u043a\u0441", None))
        self.label_RPosition.setText(QCoreApplication.translate("Create_Frame", u"\u041f\u043e\u0437\u0438\u0446\u0438\u044f", None))
        self.lineEdit_RName.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"My_Beam", None))
        self.lineEdit_RProfile.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"I30B1_20_93", None))
        self.lineEdit_RMaterial.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"C245", None))
        self.lineEdit_RClass.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"20", None))
        self.lineEdit_RPrefix.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"My_B", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("Create_Frame", u"\u041a\u043e\u043b\u043e\u043d\u043d\u0430", None))
        self.label_CName.setText(QCoreApplication.translate("Create_Frame", u"\u041d\u0430\u0438\u043c\u0435\u043d\u043e\u0432\u0430\u043d\u0438\u0435", None))
        self.label_CPofile.setText(QCoreApplication.translate("Create_Frame", u"\u041f\u0440\u043e\u0444\u0438\u043b\u044c", None))
        self.label_CMaterial.setText(QCoreApplication.translate("Create_Frame", u"\u041c\u0430\u0442\u0435\u0440\u0438\u0430\u043b", None))
        self.label_CClass.setText(QCoreApplication.translate("Create_Frame", u"\u041a\u043b\u0430\u0441\u0441", None))
        self.label_CPrefix.setText(QCoreApplication.translate("Create_Frame", u"\u041f\u0440\u0435\u0444\u0438\u043a\u0441", None))
        self.label_CPosition.setText(QCoreApplication.translate("Create_Frame", u"\u041f\u043e\u0437\u0438\u0446\u0438\u044f", None))
        self.lineEdit_CName.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"My_Column", None))
        self.lineEdit_CProfile.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"I30K1_20_93", None))
        self.lineEdit_CMaterial.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"C245", None))
        self.lineEdit_CClass.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"5", None))
        self.lineEdit_CPrefix.setPlaceholderText(QCoreApplication.translate("Create_Frame", u"My_C", None))
        self.pushButton.setText(QCoreApplication.translate("Create_Frame", u"\u0421\u043e\u0437\u0434\u0430\u0442\u044c \u0440\u0430\u043c\u0443", None))
    # retranslateUi


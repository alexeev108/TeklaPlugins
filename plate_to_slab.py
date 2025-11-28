import copy
import re

import clr

pathDLL_1 = 'U:/PDG/StructuralTemplates/TeklaPlugins/CoordinatesRounding/Tekla.Structures.Model.dll'
pathDLL_2 = 'U:/PDG/StructuralTemplates/TeklaPlugins/CoordinatesRounding/Tekla.Structures.dll'

clr.AddReference(pathDLL_1)
clr.AddReference(pathDLL_2)

import Tekla.Structures.Model as tsm
import Tekla.Structures.Model.UI as tsmui

from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from ui.plate_to_slab import Ui_Form

class Window(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)

        self.ui.textEdit.setReadOnly(True)
        self.ui.pushButton_choiceallign.setEnabled(False)

        self.setWindowTitle('PlateToSlab')

        self.ui.comboBox.addItems(['B5', 'B7,5', 'B5', 'B10', 'B12,5',
                                   'B15', 'B20', 'B25', 'B30', 'B35',
                                   'B40', 'B45', 'B50', 'B55', 'B60',
                                   'B65', 'B70', 'B75', 'B80'])

        self.initSignals()

    def initSignals(self):
        self.ui.pushButton_choice.clicked.connect(self.onPushButton_choice)
        self.ui.pushButton_choiceallign.clicked.connect(self.onPushButton_choiceallign)

    def onPushButton_choice(self):
        self.ui.label_choice.setText('Объекты не выбраны')
        self.ui.label_result_1.setText('')
        self.ui.textEdit.clear()
        object_list = []
        string = ''
        choice = tsmui.ModelObjectSelector()
        for i in choice.GetSelectedObjects():
            object_list.append(i)
            if len(object_list) == 0:
                self.ui.label_choice.setText('Объекты не выбраны')
            else:
                if i.Type.ToString() == 'PLATE' or i.Type.ToString() == 'SLAB':
                    self.ui.label_choice.setText(f'Выбрано объектов: {len(object_list)}')
                    string += f'\n{len(object_list)}. {i.Name}, Профиль: {i.Profile.ProfileString}, Класс: {i.Class}'
                    self.ui.textEdit.setText(f'Выбранные объекты:\n'
                                             f'{string}')
                else:
                    self.ui.label_choice.setText(f'Выбрано объектов: {len(object_list)}')
                    string += (f'\n{len(object_list)}. Вырез: {i.OperativePart.Name}, '
                               f'Профиль: {i.OperativePart.Profile.ProfileString}, '
                               f'Класс: {i.OperativePart.Class}')
                    self.ui.textEdit.setText(f'Выбранные объекты:\n'
                                             f'{string}')
        # print(object_list)
        for obj in object_list:
            string = obj.Material.MaterialString
            if obj.Type.ToString() != 'PLATE':
                self.ui.pushButton_choiceallign.setEnabled(False)
                self.ui.label_result_1.setText('Выберете объекты типа "Контурная пластина"')
                # print(obj.Type.ToString())
            elif obj.Type.ToString() == 'PLATE':
                self.ui.pushButton_choiceallign.setEnabled(True)
            # elif obj.Type.ToString() == 'SLAB' and obj.Material.MaterialString == 'B35':
            #     finded = re.findall('\d+', string)
        # self.ui.pushButton_choiceallign.setEnabled(True)

    def onPushButton_choiceallign(self):
        test_model = MyModel()
        choice = tsmui.ModelObjectSelector()
        objects = []
        parts = []
        cuts = []
        for i in choice.GetSelectedObjects():
            # i.GetBooleans().MoveNext()
            objects.append(i)
            i.Delete()

        for obj in objects:
            string_profile = obj.Profile.ProfileString
            finded_profile = re.findall('\d+', string_profile)
            needed_profile = ''.join(finded_profile)

            obj.Material.MaterialString = self.ui.comboBox.currentText()
            obj.Profile.ProfileString = needed_profile

            # obj.Delete()
            obj.Insert()

        self.ui.label_result_1.setText('Преобразование успешно произведено')

        test_model.CommitChanges()

        self.ui.textEdit.clear()
        self.ui.label_choice.setText('Объекты не выбраны')

class MyModel(tsm.Model):
    def __init__(self):
        super().__init__()

class Plate(tsm.ContourPlate):
    def __init__(self):
        super().__init__()


if __name__ == "__main__":
    app = QtWidgets.QApplication()

    window = Window()
    window.show()

    app.exec()
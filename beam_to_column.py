import clr

pathDLL_1 = 'U:/PDG/StructuralTemplates/TeklaPlugins/CoordinatesRounding/Tekla.Structures.Model.dll'
pathDLL_2 = 'U:/PDG/StructuralTemplates/TeklaPlugins/CoordinatesRounding/Tekla.Structures.dll'

clr.AddReference(pathDLL_1)
clr.AddReference(pathDLL_2)

import Tekla.Structures.Model as tsm
import Tekla.Structures.Model.UI as tsmui

from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from ui.beam_to_column import Ui_Form

class Window(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)

        self.ui.textEdit.setReadOnly(True)
        self.ui.pushButton_choiceallign.setEnabled(False)

        self.setWindowTitle('BeamToColumn')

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
                self.ui.label_choice.setText(f'Выбрано объектов: {len(object_list)}')
                string += f'\n{len(object_list)}. {i.Name}, Профиль: {i.Profile.ProfileString}, Класс: {i.Class}'
                self.ui.textEdit.setText(f'Выбранные объекты:\n'
                                         f'{string}')

        for obj in object_list:
            if (obj.StartPoint.Z - obj.EndPoint.Z) == 0:
                self.ui.pushButton_choiceallign.setEnabled(False)
                self.ui.label_result_1.setText('Выберете только объекты К- или К')
            elif (obj.StartPoint.Z - obj.EndPoint.Z) != 0:
                self.ui.pushButton_choiceallign.setEnabled(True)

    def onPushButton_choiceallign(self):
        test_model = MyModel()
        choice = tsmui.ModelObjectSelector()
        objects = []
        for i in choice.GetSelectedObjects():
            objects.append(i)
            i.Delete()
        for obj in objects:
            # if (((-5.0 < (obj.StartPoint.X - obj.EndPoint.X) < 5.0) or
            #       (-5.0 < (obj.StartPoint.Y - obj.EndPoint.Y) < 5.0)) and
            #       ((obj.StartPoint.Z - obj.EndPoint.Z) != 0)):
            if obj.Type.ToString() == 'COLUMN':
                self.ui.textEdit.clear()
                self.ui.label_result_1.setText('Объекты уже являются колоннами')
            else:
                obj.EndPoint.X = obj.StartPoint.X
                obj.EndPoint.Y = obj.StartPoint.Y
                self.ui.label_result_1.setText('Преобразование успешно произведено')

            obj.Insert()

        test_model.CommitChanges()

        self.ui.textEdit.clear()
        self.ui.label_choice.setText('Объекты не выбраны')

class MyModel(tsm.Model):
    def __init__(self):
        super().__init__()


if __name__ == "__main__":
    app = QtWidgets.QApplication()

    window = Window()
    window.show()

    app.exec()
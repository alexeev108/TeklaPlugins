import clr

pathDLL_1 = 'U:/PDG/StructuralTemplates/TeklaPlugins/CoordinatesRounding/Tekla.Structures.Model.dll'
pathDLL_2 = 'U:/PDG/StructuralTemplates/TeklaPlugins/CoordinatesRounding/Tekla.Structures.dll'

clr.AddReference(pathDLL_1)
clr.AddReference(pathDLL_2)

import Tekla.Structures.Model as tsm
import Tekla.Structures.Model.UI as tsmui

from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from ui.coord_round import Ui_Form

class Window(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)

        self.ui.pushButton_choiceallign.setEnabled(False)
        self.ui.textEdit.setReadOnly(True)

        self.setWindowTitle('CoordinatesRounding')

        self.initSignals()

    def initSignals(self):
        self.ui.pushButton_choice.clicked.connect(self.onPushButton_choice)
        self.ui.pushButton_choiceallign.clicked.connect(self.onPushButton_choiceallign)
        self.ui.pushButton_allign.clicked.connect(self.onPushButton_allign)

    def onPushButton_choice(self):
        self.ui.label_choice.setText('Объекты не выбраны')

        self.ui.label_result_1.setText('')
        self.ui.label_result_2.setText('')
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

        if self.ui.label_choice.text() == 'Объекты не выбраны':
            self.ui.pushButton_choiceallign.setEnabled(False)
        else:
            self.ui.pushButton_choiceallign.setEnabled(True)

    def onPushButton_choiceallign(self):
        test_model = MyModel()
        choice = tsmui.ModelObjectSelector()
        objects = []
        for i in choice.GetSelectedObjects():
            objects.append(i)
            i.Delete()
        for obj in objects:
            try:
                obj.StartPoint.X = int(round(obj.StartPoint.X / 5.0) * 5)
                obj.StartPoint.Y = int(round(obj.StartPoint.Y / 5.0) * 5)
                obj.EndPoint.X = int(round(obj.EndPoint.X / 5.0) * 5)
                obj.EndPoint.Y = int(round(obj.EndPoint.Y / 5.0) * 5)
            except:
                for el in obj.Contour.ContourPoints:
                    el.X = int(round(el.X / 5.0) * 5)
                    el.Y = int(round(el.Y / 5.0) * 5)
            obj.Insert()

        test_model.CommitChanges()

        self.ui.pushButton_allign.setEnabled(True)
        self.ui.pushButton_choiceallign.setEnabled(False)
        self.ui.textEdit.clear()
        self.ui.label_choice.setText('Объекты не выбраны')
        self.ui.label_result_1.setText('Укругление успешно произведено')

    def onPushButton_allign(self):
        test_model = MyModel()

        for beam in (test_model.GetModelObjectSelector().
                GetAllObjectsWithType(tsm.ModelObject.ModelObjectEnum.BEAM)):

            beam.StartPoint.X = int(round(beam.StartPoint.X / 5.0) * 5)
            beam.StartPoint.Y = int(round(beam.StartPoint.Y / 5.0) * 5)
            beam.EndPoint.X = int(round(beam.EndPoint.X / 5.0) * 5)
            beam.EndPoint.Y = int(round(beam.EndPoint.Y / 5.0) * 5)

            beam.Delete()
            beam.Insert()

        for plate in (test_model.GetModelObjectSelector().
                GetAllObjectsWithType(tsm.ModelObject.ModelObjectEnum.CONTOURPLATE)):
            for el in plate.Contour.ContourPoints:
                el.X = int(round(el.X / 5.0) * 5)
                el.Y = int(round(el.Y / 5.0) * 5)

            plate.Delete()
            plate.Insert()

        test_model.CommitChanges()

        self.ui.label_result_2.setText('Укругление успешно произведено')


class MyModel(tsm.Model):
    def __init__(self):
        super().__init__()


if __name__ == "__main__":
    app = QtWidgets.QApplication()

    window = Window()
    window.show()

    app.exec()
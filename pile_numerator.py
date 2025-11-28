import clr
import math
import re

pathDLL_1 = 'U:/PDG/StructuralTemplates/TeklaPlugins/PileNumerator/Tekla.Structures.Model.dll'
pathDLL_2 = 'U:/PDG/StructuralTemplates/TeklaPlugins/PileNumerator/Tekla.Structures.dll'

clr.AddReference(pathDLL_1)
clr.AddReference(pathDLL_2)

import Tekla.Structures.Model as tsm
import Tekla.Structures.Model.UI as tsmui

from PySide6 import QtWidgets
from PySide6.QtCore import Qt
from ui.pile_numerator import Ui_Form

class Window(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Form()
        self.ui.setupUi(self)

        self.setWindowFlag(Qt.WindowStaysOnTopHint, True)

        self.ui.pushButton_choiceallign.setEnabled(False)
        self.ui.pushButton_new.setEnabled(False)

        self.setWindowTitle('PileNumerator')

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
        pattern_1 = re.compile(r"Сб-")
        pattern_2 = re.compile(r"D")
        objects = []
        parts = []
        for i in choice.GetSelectedObjects():
            objects.append(i)
        for beam in (test_model.GetModelObjectSelector().GetAllObjectsWithType(tsm.ModelObject.ModelObjectEnum.BEAM)):
            match_obj_1 = pattern_1.search(beam.Name)
            match_obj_2 = pattern_2.search(beam.Profile.ProfileString)
            if match_obj_1 and match_obj_2:
                parts.append(beam)

        for beam in choice.GetSelectedObjects():
            match_obj_1 = pattern_1.search(beam.Name)
            match_obj_2 = pattern_2.search(beam.Profile.ProfileString)
            x = beam.GetUserProperty('Pile_Number', '')
            if x[0] == True:
                self.ui.pushButton_allign.setEnabled(True)
                self.ui.pushButton_choiceallign.setEnabled(False)
                self.ui.textEdit.clear()
                self.ui.label_choice.setText('Объекты не выбраны')
                self.ui.label_result_1.setText('Выбранные объекты уже пронумерованы')
            else:
                if match_obj_1 and match_obj_2:
                    beam.SetUserProperty('Pile_Number', str(len(parts) - len(objects) + 1))
                    objects.pop(-1)

                test_model.CommitChanges()

                self.ui.pushButton_allign.setEnabled(True)
                self.ui.pushButton_choiceallign.setEnabled(False)
                self.ui.textEdit.clear()
                self.ui.label_choice.setText('Объекты не выбраны')
                self.ui.label_result_1.setText('Нумерация успешно произведена')

    def onPushButton_allign(self):
        test_model = MyModel()
        path_inp = test_model.GetInfo().ModelPath + '\objects_ru_PDMS.inp'

        pattern_1 = re.compile(r"Сб-")
        pattern_2 = re.compile(r"D")
        object_item = []
        object_all = []
        i = 0

        for beam in (test_model.GetModelObjectSelector().GetAllObjectsWithType(tsm.ModelObject.ModelObjectEnum.BEAM)):
            match_obj_1 = pattern_1.search(beam.Name)
            match_obj_2 = pattern_2.search(beam.Profile.ProfileString)
            if match_obj_1 and match_obj_2:
                to_object = math.sqrt(beam.StartPoint.X ** 2 + beam.StartPoint.Y ** 2)
                object_all.append([beam, beam.StartPoint.X, beam.StartPoint.Y, to_object])

                object_item[beam.Identifier.GUID.ToString()] = [beam, beam.StartPoint.X, beam.StartPoint.Y, to_object]
        print(object_all)
        index = 0
        while index < len(object_all):
            print(object_all[index])
            index += 1



        # for k, v in object_item.items():
        #     if (round(v[1] % 5, 1)) != 0 and (round(v[2] % 5, 1)) != 0:
        #         length_min[k] = v
        #     else:
        #         min_xy[k] = v
        # for key, item in length_min.items():
        #     if item[2] < 0:
        #         item[2] = (-1) * item[3]
        #         item[1] = 0
        #     else:
        #         item[2] = item[3]
        #         item[1] = 0
        #
        # min_l = {k: v for k, v in sorted(length_min.items(), key=lambda item: item[1][3])}
        # x_min_l = {k: v for k, v in sorted(length_min.items(), key=lambda item: item[1][1])}
        # y_min_l = {k: v for k, v in sorted(x_min_l.items(), key=lambda item: item[1][2])}
        # print(y_min_l)
        #
        # x_min = {k: v for k, v in sorted(object_item.items(), key=lambda item: item[1][1])}
        # y_min = {k: v for k, v in sorted(x_min.items(), key=lambda item: item[1][2])}
        # print(x_min)

        # for key, item in y_min_l.items():
        #     i += 1
        #     item.append(i)
        #     item[0].Delete()
        #     item[0].Insert()
        #     item[0].SetUserProperty('Pile_Number', str(item[4]))
        # # print(y_min)
        # for key, item in y_min.items():
        #     i += 1
        #     item.append(i)
        #     item[0].Delete()
        #     item[0].Insert()
        #     item[0].SetUserProperty('Pile_Number', str(item[4]))
        #
        # test_model.CommitChanges()
        #
        # with open('objects_ru_PDMS.inp', 'r') as f1, open(path_inp, 'w') as f2:
        #     f2.write(f1.read())
        #
        # self.ui.label_result_2.setText('Нумерация успешно произведена')


class MyModel(tsm.Model):
    def __init__(self):
        super().__init__()

if __name__ == "__main__":
    app = QtWidgets.QApplication()

    window = Window()
    window.show()

    app.exec()
import clr

pathDLL_1 = 'C:/Program Files/Tekla Structures/2021.0/nt/bin/plugins/Tekla.Structures.Model.dll'
pathDLL_2 = 'C:/Program Files/Tekla Structures/2021.0/nt/bin/plugins/Tekla.Structures.dll'
clr.AddReference(pathDLL_1)
clr.AddReference(pathDLL_2)

import Tekla.Structures.Model as tsm
import Tekla.Structures.Model.UI as tsmui
import Tekla.Structures.Geometry3d as tsg

from PySide6 import QtWidgets
from ui.create_frame import Ui_Create_Frame

class Window(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Create_Frame()
        self.ui.setupUi(self)
        self.combobox_list = ['Середина', 'Спереди', 'Сзади']
        self.ui.comboBox_RPosition.setPlaceholderText(self.combobox_list[0])
        self.ui.comboBox_RPosition.addItems(self.combobox_list)
        self.ui.comboBox_CPosition.setPlaceholderText(self.combobox_list[0])
        self.ui.comboBox_CPosition.addItems(self.combobox_list)

        self.initSignals()

    def initSignals(self):
        self.ui.pushButton.clicked.connect(self.onPushButton)

    def onPushButton(self):
        self.get_information()

        picker = tsmui.Picker()
        points_list = list(picker.PickPoints(tsmui.Picker.PickPointEnum.PICK_TWO_POINTS))
        self.p1 = points_list[0]
        self.p2 = points_list[1]

        vectorX = tsg.Vector(self.p2.X - self.p1.X, self.p2.Y - self.p1.Y, self.p2.Z - self.p1.Z)
        vectorZ = tsg.Vector(0, 0, 1)
        vectorY = tsg.Vector(vectorZ.Cross(vectorX))
        vectorX.Normalize()

        test_model = MyModel()
        curTp = test_model.GetWorkPlaneHandler().GetCurrentTransformationPlane()
        newTp = tsm.TransformationPlane(self.p1, vectorX, vectorY)
        test_model.GetWorkPlaneHandler().SetCurrentTransformationPlane(newTp)

        self.create_frame()

        test_model.CommitChanges()
        test_model.GetWorkPlaneHandler().SetCurrentTransformationPlane(curTp)
        test_model.CommitChanges()

    def get_information(self):
        self.l1 = float(self.ui.lineEdit_L1.text())
        self.h1 = float(self.ui.lineEdit_H1.text())
        self.h2 = float(self.ui.lineEdit_H2.text())

        self.name_b = self.ui.lineEdit_RName.text()
        self.material_b = self.ui.lineEdit_RMaterial.text()
        self.profile_b = self.ui.lineEdit_RProfile.text()
        self.assembly_prefix_b = self.ui.lineEdit_RPrefix.text()
        self.color_b = self.ui.lineEdit_RClass.text()
        self.position_b = self.ui.comboBox_RPosition.currentIndex()

        self.name_c = self.ui.lineEdit_CName.text()
        self.material_c = self.ui.lineEdit_CMaterial.text()
        self.profile_c = self.ui.lineEdit_CProfile.text()
        self.assembly_prefix_c = self.ui.lineEdit_CPrefix.text()
        self.color_c = self.ui.lineEdit_CClass.text()
        self.position_c = self.ui.comboBox_CPosition.currentIndex()

    def create_frame(self):
        test_frame = MyFrame(self.l1, self.h1, self.h2)

        for c in range(0, len(test_frame.column_list), 2):
            test_column = MyColumn(test_frame.column_list[c], test_frame.column_list[c + 1], self.name_c,
                               self.material_c, self.profile_c, self.assembly_prefix_c, self.color_c,
                               self.position_c)
            test_column.Insert()

        for b in range(0, len(test_frame.beam_list), 2):
            test_beam = MyBeam(test_frame.beam_list[b], test_frame.beam_list[b + 1], self.name_b,
                                   self.material_b, self.profile_b, self.assembly_prefix_b, self.color_b,
                                   self.position_b)
            test_beam.Insert()


class MyBeam(tsm.Beam):
    def __init__(self, p1, p2, name, material, profile, assembly_prefix, color, position):
        super().__init__()
        self.Name = name
        self.Material.MaterialString = material
        self.Profile.ProfileString = profile
        self.PartNumber.Prefix = 'Alex'
        self.PartNumber.StartNumber = 1
        self.AssemblyNumber.Prefix = assembly_prefix
        self.AssemblyNumber.StartNumber = 1
        self.Class = color
        match position:
            case 0:
                self.Position.Plane = tsm.Position.PlaneEnum.MIDDLE
            case 1:
                self.Position.Plane = tsm.Position.PlaneEnum.RIGHT
            case 2:
                self.Position.Plane = tsm.Position.PlaneEnum.LEFT
        # self.Position.Depth = tsm.Position.DepthEnum.MIDDLE
        # self.Position.Rotation = tsm.Position.RotationEnum.TOP
        self.StartPoint = p1
        self.EndPoint = p2


class MyColumn(tsm.Beam):
    def __init__(self, p1, p2, name, material, profile, assembly_prefix, color, position):
        super().__init__()
        self.Name = name
        self.Material.MaterialString = material
        self.Profile.ProfileString = profile
        self.PartNumber.Prefix = 'Alex'
        self.PartNumber.StartNumber = 1
        self.AssemblyNumber.Prefix = assembly_prefix
        self.AssemblyNumber.StartNumber = 1
        self.Class = color
        match position:
            case 0:
                self.Position.Plane = tsm.Position.PlaneEnum.MIDDLE
            case 1:
                self.Position.Plane = tsm.Position.PlaneEnum.RIGHT
            case 2:
                self.Position.Plane = tsm.Position.PlaneEnum.LEFT
        # self.Position.Depth = tsm.Position.DepthEnum.MIDDLE
        # self.Position.Rotation = tsm.Position.RotationEnum.TOP
        self.StartPoint = p1
        self.EndPoint = p2


class MyFrame:
    def __init__(self, l1, h1, h2):
        self.l1 = l1
        self.h1 = h1
        self.h2 = h2
        self.column_list = []
        self.beam_list = []
        # Создаем точки колонны
        self.c1StartPoint = tsg.Point(0, 0, 0)
        self.c1EndPoint = tsg.Point(0, 0, self.h1)
        self.c2StartPoint = tsg.Point(self.l1, 0, 0)
        self.c2EndPoint = tsg.Point(self.l1, 0, self.h1)
        # Заполняем список точек колонн
        self.column_list.append(self.c1StartPoint)
        self.column_list.append(self.c1EndPoint)
        self.column_list.append(self.c2StartPoint)
        self.column_list.append(self.c2EndPoint)
        # Создаем точки ригелей
        self.b1StartPoint = tsg.Point(0, 0, self.h1)
        self.b1EndPoint = tsg.Point(self.l1 / 2, 0, self.h1 + self.h2)
        self.b2StartPoint = tsg.Point(self.l1 / 2, 0, self.h1 + self.h2)
        self.b2EndPoint = tsg.Point(self.l1, 0, self.h1)
        # Заполняем список точек балок
        self.beam_list.append(self.b1StartPoint)
        self.beam_list.append(self.b1EndPoint)
        self.beam_list.append(self.b2StartPoint)
        self.beam_list.append(self.b2EndPoint)


class MyModel(tsm.Model):
    def __init__(self):
        super().__init__()


if __name__ == "__main__":
    app = QtWidgets.QApplication()

    window = Window()
    window.show()

    app.exec()
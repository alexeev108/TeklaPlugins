import clr

pathDLL_1 = 'C:/Program Files/Tekla Structures/2021.0/nt/bin/plugins/Tekla.Structures.Model.dll'
pathDLL_2 = 'C:/Program Files/Tekla Structures/2021.0/nt/bin/plugins/Tekla.Structures.dll'
clr.AddReference(pathDLL_1)
clr.AddReference(pathDLL_2)

import Tekla.Structures.Model as tsm
import Tekla.Structures.Geometry3d as tsg

from PySide6 import QtWidgets
from ui.create_beam import Ui_Form


class Window(QtWidgets.QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.initSignals()

    def initSignals(self):
        self.ui.pushButton.clicked.connect(self.onPushButton)
        self.ui.pushButton_2.clicked.connect(self.onPushButton_2)

    def onPushButton(self):
        test_beam = MyBeam()
        test_beam.Insert()

        test_model = MyModel()
        test_model.CommitChanges()

    def onPushButton_2(self):
        test_plate = MyPlate()
        test_plate.Insert()

        test_model = MyModel()
        test_model.CommitChanges()

class MyBeam(tsm.Beam):
    def __init__(self):
        super().__init__()
        self.Name = 'My_Beam'
        self.Material.MaterialString = 'C245'
        self.Profile.ProfileString = '200*200'
        self.PartNumber.Prefix = 'Alex'
        self.PartNumber.StartNumber = 1
        self.AssemblyNumber.Prefix = 'Alex'
        self.AssemblyNumber.StartNumber = 1
        self.Class = '40'
        self.Position.Plane = tsm.Position.PlaneEnum.MIDDLE
        self.Position.Depth = tsm.Position.DepthEnum.MIDDLE
        self.Position.Rotation = tsm.Position.RotationEnum.TOP
        self.StartPoint = tsg.Point(0, 0, 0)
        self.EndPoint = tsg.Point(12000, 0, 1000)

class MyPlate(tsm.ContourPlate):
    def __init__(self):
        super().__init__()
        self.Name = 'My_Plate'
        self.Profile.ProfileString = 'PL10'
        self.Material.MaterialString = 'C245'
        self.PartNumber.Prefix = 'Alex'
        self.PartNumber.StartNumber = 1
        self.AssemblyNumber.Prefix = 'Alex'
        self.AssemblyNumber.StartNumber = 1
        self.Class = '20'
        self.ContourPoint_1 = tsm.ContourPoint(tsg.Point(0, 0, 0), tsm.Chamfer())
        self.ContourPoint_2 = tsm.ContourPoint(tsg.Point(0, 1000, 0), tsm.Chamfer())
        self.ContourPoint_3 = tsm.ContourPoint(tsg.Point(1000, 1000, 0), tsm.Chamfer())
        self.ContourPoint_4 = tsm.ContourPoint(tsg.Point(1000, 0, 0), tsm.Chamfer())
        self.Contour.AddContourPoint(self.ContourPoint_1)
        self.Contour.AddContourPoint(self.ContourPoint_2)
        self.Contour.AddContourPoint(self.ContourPoint_3)
        self.Contour.AddContourPoint(self.ContourPoint_4)

class MyModel(tsm.Model):
    def __init__(self):
        super().__init__()


if __name__ == "__main__":
    app = QtWidgets.QApplication()

    window = Window()
    window.show()

    app.exec()

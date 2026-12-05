import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class CurveArray():

    def __init__(self):
        super().__init__()
        self.submenu = self.make_submenu()
        self.name = "Curve"
        # USER-DEFINED PARAMETERS
        # Total number of copies (slider/dspinbox)
        # Polynomial coefficients (slider/dspinbox)
        #   Ax^4
        #   Bx^3
        #   Cx^2
        #   Dx
        #   E

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_form_layout = QtWidgets.QFormLayout()

        # Features here

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Curve Array Parameters")
        submenu_group_box.setLayout(submenu_form_layout)

        return submenu_group_box

    def get_submenu(self):
        return self.submenu

    def get_name(self):
        return self.name

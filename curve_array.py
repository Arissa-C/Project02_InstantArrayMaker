import maya.cmds as cmds
import sympy

from PySide2 import QtWidgets, QtCore


class CurveArray():

    def __init__(self):
        super().__init__()

        # Default parameters
        self.default_copies = 5
        self.default_spacing = 3
        self.default_a = 0
        self.default_b = 0
        self.default_c = 2
        self.default_d = 2
        self.default_d = 2

        # Main attributes
        self.submenu = self.make_submenu()
        self.reset_to_defaults()
        self.name = "Curve"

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

    def create_array(self, working_meshes, final_name):
        # Create radial array
        # INPUT: working mesh list, final group name
        pass

        sympy.integrate()

    def reset_to_defaults(self):
        pass

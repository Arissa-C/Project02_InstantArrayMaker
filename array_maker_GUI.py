import importlib

from PySide2 import QtWidgets, QtCore
from shiboken2 import wrapInstance
from linear_array import LinearArray
from radial_array import RadialArray
from curve_array import CurveArray
from scatter_array import ScatterArray

import maya.OpenMayaUI as omui


class ArrayMakerGUI(QtWidgets.QDialog):

    def __init__(self):
        super().__init__()

        # Main attributes
        self.working_meshes = []
        self.setWindowTitle("Array Maker 9000")
        self.setWindowFlag(QtCore.Qt.WindowType.Tool)

        # Create submenus and generators
        self.linear_array = LinearArray()
        self.radial_array = RadialArray()
        self.curve_array = CurveArray()
        self.scatter_array = ScatterArray()

        # Call layout and connections
        self.create_layout()
        self.create_connections()

    def create_layout(self):
        # Overall window layout, smaller sections and widgets added here

        # MAIN MENU FEATURES
        # Button, add mesh (to working list)
        # Button, remove mesh (from working list)
        # Button, reset user-defined parameters
        # Button, create final mesh in Maya scene
        # Dropdown menu, select array type
        #   Default to linear array
        #   Add correct array submenu to GUI (Call change_menu?)
        pass

    def create_connections(self):
        # Connect buttons to respective functions

        # add
        # remove
        # reset
        # create
        # change_menu
        pass

    def add_mesh(self):
        # Add mesh to working list
        # INPUT: selected mesh in Maya
        pass

    def remove_mesh(self):
        # Remove mesh from working list
        # INPUT: selected mesh in Maya
        pass

    def reset_values(self):
        # Reset user-defined parameters
        # INPUT: value given by array selector dropdown
        pass

    def create(self):
        # Create mesh in Maya
        # INPUT: value given by array selector dropdown
        pass

    def change_menu(self):
        # Change GUI to display correct submenu
        # INPUT: value given by array selector dropdown
        pass

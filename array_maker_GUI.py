import importlib

from PySide2 import QtWidgets, QtCore
import maya.cmds as cmds

import linear_array
import radial_array
import curve_array
import scatter_array

from shiboken2 import wrapInstance
'''
from linear_array import LinearArray
from radial_array import RadialArray
from curve_array import CurveArray
from scatter_array import ScatterArray
'''

import maya.OpenMayaUI as omui


importlib.reload(linear_array)
importlib.reload(radial_array)
importlib.reload(curve_array)
importlib.reload(scatter_array)


def get_main_maya_window():
    main_window = omui.MQtUtil.mainWindow()
    return wrapInstance(int(main_window), QtWidgets.QWidget)


class ArrayMakerGUI(QtWidgets.QDialog):

    def __init__(self):
        super().__init__(parent=get_main_maya_window())

        # Main attributes
        self.working_meshes = []
        self.setWindowTitle("Array Maker 9000")
        self.setWindowFlag(QtCore.Qt.WindowType.Tool)

        # Create submenus and generators
        self.linear_array = linear_array.LinearArray()
        self.radial_array = radial_array.RadialArray()
        self.curve_array = curve_array.CurveArray()
        self.scatter_array = scatter_array.ScatterArray()
        # Must improve method to tie names (dropdown entries)
        # to actual array objects (for method calls)
        # and submenu objects. Very messy implementation right now
        self.arrays = [
            self.linear_array,
            self.radial_array,
            self.curve_array,
            self.scatter_array
        ]
        self.array_submenus = [
            self.linear_array.get_submenu(),
            self.radial_array.get_submenu(),
            self.curve_array.get_submenu(),
            self.scatter_array.get_submenu()
        ]
        self.array_names = [
            "Linear",
            "Radial",
            "Curve",
            "Scatter"
        ]
        self.current_submenu = self.array_submenus[0]

        # Call layout and connections
        self.create_layout()
        self.create_connections()

    def create_layout(self):
        # Overall window layout, smaller sections and widgets added here
        self.main_window = QtWidgets.QVBoxLayout()

        # MAIN MENU FEATURES
        # Button, add mesh (to working list)
        # Button, remove mesh (from working list)
        # Button, reset user-defined parameters
        # Button, create final mesh in Maya scene
        self.add_btn = QtWidgets.QPushButton("Add Selected Mesh")
        self.remove_btn = QtWidgets.QPushButton("Remove Selected Mesh")
        self.reset_btn = QtWidgets.QPushButton("Reset")
        self.create_btn = QtWidgets.QPushButton("Create")
        self.main_window.addWidget(self.add_btn)
        self.main_window.addWidget(self.remove_btn)
        self.main_window.addWidget(self.reset_btn)
        self.main_window.addWidget(self.create_btn)

        # Dropdown menu, select array type
        #   Default to linear array
        #   Add correct array submenu to GUI (Call change_menu?)
        self.array_dropdown = QtWidgets.QComboBox()
        self.array_dropdown.addItems(self.array_names)
        self.main_window.addWidget(self.array_dropdown)

        # Addwidget default submenu here (linear array)
        self.main_window.addWidget(self.current_submenu)

        self.setLayout(self.main_window)

    def create_connections(self):
        # Connect buttons to respective functions
        self.add_btn.clicked.connect(self.add_mesh)
        self.remove_btn.clicked.connect(self.remove_mesh)
        self.reset_btn.clicked.connect(self.reset_values)
        self.create_btn.clicked.connect(self.create)
        self.array_dropdown.activated.connect(self.change_menu)

    def add_mesh(self):
        # Add selected meshes to working list
        # Grab selected mesh via helper method
        meshes = cmds.ls(sl=True)
        for mesh in meshes:
            if mesh not in self.working_meshes:
                self.working_meshes.append(mesh)

    def remove_mesh(self):
        # Remove selected meshes from working list
        # Grab selected mesh via helper method
        meshes = cmds.ls(sl=True)
        for mesh in meshes:
            if mesh in self.working_meshes:
                self.working_meshes.remove(mesh)

    def reset_values(self):
        # Reset user-defined parameters
        # INPUT: value given by array selector dropdown
        pass

    def create(self):
        # Create mesh in Maya
        # INPUT: value given by array selector dropdown
        pass

    def change_menu(self, index):
        # Change GUI to display correct submenu
        # INPUT: new index of array selector dropdown
        self.current_submenu.hide()
        self.main_window.removeWidget(self.current_submenu)
        self.current_submenu = self.array_submenus[index]
        self.main_window.addWidget(self.current_submenu)
        self.current_submenu.show()


# Instantiate GUI and run
arrayGUI1 = ArrayMakerGUI()
arrayGUI1.show()

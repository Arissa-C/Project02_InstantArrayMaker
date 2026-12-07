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

        # Main and default attributes
        self.working_meshes = []
        self.empty_mesh_list_text = "No selected meshes\n" \
                                    "Functions will not work"
        self.final_name = "New_Array"
        self.setWindowTitle("Array Maker 9000")
        self.setWindowFlag(QtCore.Qt.WindowType.Tool)

        # Create submenus and generators
        self.linear_array = linear_array.LinearArray()
        self.radial_array = radial_array.RadialArray()
        self.curve_array = curve_array.CurveArray()
        self.scatter_array = scatter_array.ScatterArray()
        self.arrays = [
            self.linear_array,
            self.radial_array,
            self.curve_array,
            self.scatter_array
        ]
        self.current_array = self.arrays[0]
        self.current_submenu = self.arrays[0].get_submenu()

        # Call layout and connections
        self.create_layout()
        self.create_connections()

    def create_layout(self):
        # Overall window layout, smaller sections and widgets added here
        self.main_window = QtWidgets.QVBoxLayout()

        # MAIN MENU FEATURES
        # CONSIDER Checkbox, center array using original mesh transform
        self.add_btn = QtWidgets.QPushButton("Add Selected Mesh")
        self.remove_btn = QtWidgets.QPushButton("Remove Selected Mesh")
        self.clear_btn = QtWidgets.QPushButton("Clear Mesh List")
        self.reset_btn = QtWidgets.QPushButton("Reset all parameters")
        self.create_btn = QtWidgets.QPushButton("Create array")

        self.mesh_buttons = QtWidgets.QVBoxLayout()
        self.mesh_buttons.addWidget(self.add_btn)
        self.mesh_buttons.addWidget(self.remove_btn)
        self.mesh_buttons.addWidget(self.clear_btn)
        self.mesh_buttons.addWidget(self.reset_btn)
        self.mesh_buttons.addWidget(self.create_btn)

        self.mesh_list_text = QtWidgets.QLabel(self.empty_mesh_list_text)
        self.mesh_list_layout = QtWidgets.QVBoxLayout()
        self.mesh_list_layout.addWidget(self.mesh_list_text)
        self.mesh_list_outline = QtWidgets.QGroupBox("Selected Meshes:")
        self.mesh_list_outline.setLayout(self.mesh_list_layout)

        self.mesh_section = QtWidgets.QHBoxLayout()
        self.mesh_section.addLayout(self.mesh_buttons)
        self.mesh_section.addWidget(self.mesh_list_outline)
        self.main_window.addLayout(self.mesh_section)

        # Dropdown menu, select array type
        #   Default to linear array
        self.array_dropdown = QtWidgets.QComboBox()
        self.array_dropdown.addItems(
            [array.get_name() for array in self.arrays])
        self.main_window.addWidget(self.array_dropdown)

        # Addwidget default submenu here (linear array)
        self.main_window.addWidget(self.current_array.get_submenu())

        self.setLayout(self.main_window)

    def create_connections(self):
        # Connect buttons to respective functions
        self.add_btn.clicked.connect(self.add_meshes)
        self.remove_btn.clicked.connect(self.remove_meshes)
        self.clear_btn.clicked.connect(self.clear_meshes)
        self.reset_btn.clicked.connect(self.reset_values)
        self.create_btn.clicked.connect(self.create)
        self.array_dropdown.activated.connect(self.change_menu)

    def add_meshes(self):
        # Add selected meshes to working list
        # Call update mesh list display
        meshes = cmds.ls(sl=True)
        for mesh in meshes:
            if mesh not in self.working_meshes:
                self.working_meshes.append(mesh)
        self.update_mesh_list_display()

    def remove_meshes(self):
        # Remove selected meshes from working list
        # Grab selected mesh via helper method
        # Call update mesh list display
        meshes = cmds.ls(sl=True)
        for mesh in meshes:
            if mesh in self.working_meshes:
                self.working_meshes.remove(mesh)
        self.update_mesh_list_display()

    def clear_meshes(self):
        # Empty working mesh list
        self.working_meshes.clear()
        self.update_mesh_list_display()

    def update_mesh_list_display(self):
        # When called, update display to reflect contents of working_meshes
        # If empty, display default no-selection warning text
        # If elements in list, display those
        if not self.working_meshes:
            self.mesh_list_text.setText(self.empty_mesh_list_text)
        else:
            display_string = ""
            for mesh in self.working_meshes:
                display_string += str(mesh) + "\n"
            self.mesh_list_text.setText(display_string)

    def reset_values(self):
        # Reset user-defined parameters
        # (reset all submenu parameters)
        self.current_array.reset_to_defaults()

    def create(self):
        # Create mesh in Maya
        if self.working_meshes:
            self.current_array.create_array(self.working_meshes,
                                            self.final_name)

    def change_menu(self, index):
        # Change GUI to display correct submenu
        # INPUT: new index of array selector dropdown
        self.current_array.get_submenu().hide()
        self.main_window.removeWidget(self.current_array.get_submenu())
        self.current_array = self.arrays[index]
        self.main_window.addWidget(self.current_array.get_submenu())
        self.current_array.get_submenu().show()


# Instantiate GUI and run
arrayGUI1 = ArrayMakerGUI()
arrayGUI1.show()

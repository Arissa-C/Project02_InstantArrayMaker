import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class RadialArray():
    pass

    def __init__(self):
        super().__init__()
        # USER-DEFINED PARAMETERS
        # Total number of copies (slider/dspinbox)
        # Axes (dropdown)
        #   Circle XY
        #   Circle XZ
        #   Circle YZ
        #   Sphere
        # Distance from center (slider/dspinbox)

    def get_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_form_layout = QtWidgets.QFormLayout()

        # Features here

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Radial Array Parameters")
        submenu_group_box.setLayout(submenu_form_layout)

        return submenu_group_box

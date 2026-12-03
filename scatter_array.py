import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class ScatterArray():
    pass

    def __init__(self):
        super().__init__()
        # USER-DEFINED PARAMETERS
        # Total number of copies (slider/dspinbox)
        # Seed (QTextEdit)
        # X distribution width (slider/dspinbox)
        # Y distribution width (slider/dspinbox)
        # Conform to surface (checkbox)
        # Select surface (button)
        #   Sets current selected surface as surface to conform to

    def get_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_form_layout = QtWidgets.QFormLayout()

        # Features here

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Scatter Array Parameters")
        submenu_group_box.setLayout(submenu_form_layout)

        return submenu_group_box

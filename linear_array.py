import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class LinearArray():

    def __init__(self):
        super().__init__()
        # USER-DEFINED PARAMETERS
        # Total number of copies
        # X enabled
        # Spacing X
        # Y enabled
        # Spacing Y
        # Z enabled
        # Spacing Z

    def get_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_form_layout = QtWidgets.QFormLayout()

        # Features here

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Linear Array Parameters")
        submenu_group_box.setLayout(submenu_form_layout)

        return submenu_group_box

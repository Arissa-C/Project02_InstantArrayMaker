import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class LinearArray():

    def __init__(self):
        super().__init__()
        self.submenu = self.make_submenu()
        self.name = "Linear"

        # USER-DEFINED PARAMETERS
        # Total number of copies (slider/dspinbox)
        # X enabled (checkbox)
        # Spacing X (slider/dspinbox)
        # Y enabled (checkbox)
        # Spacing Y (slider/dspinbox)
        # Z enabled (checkbox)
        # Spacing Z (slider/dspinbox)

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_form_layout = QtWidgets.QFormLayout()

        # Features here
        self.test_button = QtWidgets.QPushButton("Linear Test Button")
        submenu_form_layout.addWidget(self.test_button)

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Linear Array Parameters")
        submenu_group_box.setLayout(submenu_form_layout)

        return submenu_group_box

    def get_submenu(self):
        return self.submenu

    def get_name(self):
        return self.name

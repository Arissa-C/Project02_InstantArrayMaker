import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class LinearArray():

    def __init__(self):
        super().__init__()
        self.submenu = self.make_submenu()
        self.name = "Linear"

        # USER-DEFINED PARAMETERS
        # X enabled (checkbox)
        # X copies (slider/dspinbox)
        # X spacing (slider/dspinbox)
        # Y enabled (checkbox)
        # Y copies (slider/dspinbox)
        # Y spacing (slider/dspinbox)
        # Z enabled (checkbox)
        # Z copies (slider/dspinbox)
        # Z spacing (slider/dspinbox)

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

    def create_array():
        # Loop based on number
        #   If checkbox not enabled, loop only once in x/y/z
        #       Ranges default to 0
        #
        #   Calculate coordinates
        #       Coord = [0,0,0]
        #       For X (loop w/ range), add spacing*index
        #           For Y (loop w/ range), add spacing*index
        #               For Z (loop w/ range), add spacing*index
        #                   Duplicate mesh
        #                   Move to coords
        #   
        #   
        pass

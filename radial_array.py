import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class RadialArray():

    def __init__(self):
        super().__init__()
        
        # USER-DEFINED PARAMETERS
        # Type (dropdown? radio buttons?)
        #   Circle
        #   Sphere
        # Number of copies (spinbox)
        # Distance from center (slider/dspinbox)

        # Main attributes
        self.submenu = self.make_submenu()
        self.reset_to_defaults()
        self.name = "Radial"

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_form_layout = QtWidgets.QFormLayout()

        # Features here
        self.test_button = QtWidgets.QPushButton("Radial Test Button")
        submenu_form_layout.addWidget(self.test_button)

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Radial Array Parameters")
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

    def reset_to_defaults(self):
        pass

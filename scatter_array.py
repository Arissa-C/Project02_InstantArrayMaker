import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class ScatterArray():
    pass

    def __init__(self):
        super().__init__()

        # USER-DEFINED PARAMETERS
        # Total number of copies (slider/dspinbox)
        # X distribution width (slider/dspinbox)
        # Y distribution width (slider/dspinbox)
        # Conform to surface (checkbox)
        #   Conform to surface x values
        #   Conform to surface y values
        #   Conform to surface z values
        # Select surface (button)
        #   Sets current selected surface as surface to conform to

        # Default parameters
        self.default_copies = 10
        self.default_x_width = 20.0
        self.default_y_width = 20.0
        self.default_z_width = 20.0

        # Main attributes
        self.submenu = self.make_submenu()
        self.reset_to_defaults()
        self.name = "Scatter"

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_form_layout = QtWidgets.QFormLayout()

        # Features here

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Scatter Array Parameters")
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

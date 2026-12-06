import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class RadialArray():

    def __init__(self):
        super().__init__()

        # USER-DEFINED PARAMETERS
        # Number of copies (spinbox)
        # Distance from center (slider/dspinbox)
        # Parameter defaults
        self.default_copies = 5
        self.default_radius = 3.0

        # Main attributes
        self.submenu = self.make_submenu()
        self.reset_to_defaults()
        self.name = "Radial"

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_layout = QtWidgets.QFormLayout()

        # Features here
        self.copies_input = QtWidgets.QSpinBox()
        self.copies_input.setMinimum(1)
        self.copies_label = QtWidgets.QLabel("Copies around circle")
        submenu_layout.addRow(self.copies_label, self.copies_input)

        self.radius_input = QtWidgets.QDoubleSpinBox()
        self.radius_input.setMinimum(0.1)
        self.radius_label = QtWidgets.QLabel("Distance from center")
        submenu_layout.addRow(self.radius_label, self.radius_input)

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Radial Array Parameters")
        submenu_group_box.setLayout(submenu_layout)

        return submenu_group_box

    def get_submenu(self):
        return self.submenu

    def get_name(self):
        return self.name

    def create_array(self, working_meshes, final_name):
        # Create radial array
        # INPUT: working mesh list, final group name
        
        # Use same duplicate method from linear_array

        # Set up list to be grouped later

        # Actual array loop

        # Cleanup
        pass

    def reset_to_defaults(self):
        self.copies_input.setValue(self.default_copies)
        self.radius_input.setValue(self.default_radius)

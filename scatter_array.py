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
        self.default_x_enabled = QtCore.Qt.CheckState.Checked
        self.default_x_copies = 10
        self.default_x_width = 20
        self.default_y_enabled = QtCore.Qt.CheckState.Checked
        self.default_y_copies = 10
        self.default_y_width = 20
        self.default_z_enabled = QtCore.Qt.CheckState.Checked
        self.default_z_copies = 10
        self.default_z_width = 20

        # Main attributes
        self.submenu = self.make_submenu()
        self.reset_to_defaults()
        self.name = "Scatter"

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_layout = QtWidgets.QFormLayout()

        # Features here
        check_row_label = QtWidgets.QLabel("Axes enabled")
        check_row = QtWidgets.QHBoxLayout()
        self.x_enable_checkbox = QtWidgets.QCheckBox("X axis")
        check_row.addWidget(self.x_enable_checkbox)
        self.y_enable_checkbox = QtWidgets.QCheckBox("Y axis")
        check_row.addWidget(self.y_enable_checkbox)
        self.z_enable_checkbox = QtWidgets.QCheckBox("Z axis")
        check_row.addWidget(self.z_enable_checkbox)
        submenu_layout.addWidget(check_row_label)
        submenu_layout.addLayout(check_row)

        submenu_layout.addSpacing(10)
        copies_row_label = QtWidgets.QLabel("Copies per axis")
        copies_row = QtWidgets.QHBoxLayout()
        self.x_copies_input = QtWidgets.QSpinBox()
        self.x_copies_input.setMinimum(1)
        copies_row.addWidget(self.x_copies_input)
        self.y_copies_input = QtWidgets.QSpinBox()
        self.y_copies_input.setMinimum(1)
        copies_row.addWidget(self.y_copies_input)
        self.z_copies_input = QtWidgets.QSpinBox()
        self.z_copies_input.setMinimum(1)
        copies_row.addWidget(self.z_copies_input)
        submenu_layout.addWidget(copies_row_label)
        submenu_layout.addLayout(copies_row)

        submenu_layout.addSpacing(10)
        width_row_label = QtWidgets.QLabel("Distribution width per axis")
        width_row = QtWidgets.QHBoxLayout()
        self.x_width_input = QtWidgets.QSpinBox()
        self.x_width_input.setMinimum(1)
        width_row.addWidget(self.x_width_input)
        self.y_width_input = QtWidgets.QSpinBox()
        self.y_width_input.setMinimum(1)
        width_row.addWidget(self.y_width_input)
        self.z_width_input = QtWidgets.QSpinBox()
        self.z_width_input.setMinimum(1)
        width_row.addWidget(self.z_width_input)
        submenu_layout.addWidget(width_row_label)
        submenu_layout.addLayout(width_row)

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Scatter Array Parameters")
        submenu_group_box.setLayout(submenu_layout)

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
        self.x_enable_checkbox.setCheckState(self.default_x_enabled)
        self.y_enable_checkbox.setCheckState(self.default_y_enabled)
        self.z_enable_checkbox.setCheckState(self.default_z_enabled)
        self.x_copies_input.setValue(self.default_x_copies)
        self.y_copies_input.setValue(self.default_y_copies)
        self.z_copies_input.setValue(self.default_z_copies)
        self.x_width_input.setValue(self.default_x_width)
        self.y_width_input.setValue(self.default_y_width)
        self.z_width_input.setValue(self.default_z_width)

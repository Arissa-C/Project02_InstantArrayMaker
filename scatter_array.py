import maya.cmds as cmds
import random

from PySide2 import QtWidgets, QtCore


class ScatterArray():
    pass

    def __init__(self):
        super().__init__()

        # USER-DEFINED PARAMETERS
        # Low-priority features that may be left out in final for practicality
        # Conform to surface (checkbox)
        #   Conform to surface x values
        #   Conform to surface y values
        #   Conform to surface z values
        # Select surface (button)
        #   Sets current selected surface as surface to conform to

        # Default parameters
        self.default_copies = 10
        self.default_x_enabled = QtCore.Qt.CheckState.Checked
        self.default_x_width = 10.0
        self.default_y_enabled = QtCore.Qt.CheckState.Checked
        self.default_y_width = 10.0
        self.default_z_enabled = QtCore.Qt.CheckState.Checked
        self.default_z_width = 10.0
        self.default_center_enabled = QtCore.Qt.CheckState.Checked

        # Main attributes
        self.submenu = self.make_submenu()
        self.reset_to_defaults()
        self.name = "Scatter"

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_layout = QtWidgets.QVBoxLayout()

        # Features here
        copies_row_label = QtWidgets.QLabel("Copies")
        copies_row = QtWidgets.QHBoxLayout()
        self.copies_input = QtWidgets.QSpinBox()
        self.copies_input.setRange(1, 1000)
        copies_row.addWidget(copies_row_label)
        copies_row.addWidget(self.copies_input)
        submenu_layout.addLayout(copies_row)

        submenu_layout.addSpacing(10)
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
        width_row_label = QtWidgets.QLabel("Scatter width per axis")
        width_row = QtWidgets.QHBoxLayout()
        self.x_width_input = QtWidgets.QDoubleSpinBox()
        self.x_width_input.setRange(0.1, 1000.0)
        width_row.addWidget(self.x_width_input)
        self.y_width_input = QtWidgets.QDoubleSpinBox()
        self.y_width_input.setRange(0.1, 1000.0)
        width_row.addWidget(self.y_width_input)
        self.z_width_input = QtWidgets.QDoubleSpinBox()
        self.z_width_input.setRange(0.1, 1000.0)
        width_row.addWidget(self.z_width_input)
        submenu_layout.addWidget(width_row_label)
        submenu_layout.addLayout(width_row)

        submenu_layout.addSpacing(10)
        self.center_checkbox = QtWidgets.QCheckBox(
            "Center array around original mesh")
        submenu_layout.addWidget(self.center_checkbox)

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

        # Duplicate working meshes and group into reference group
        # Preserves relative transforms of original meshes
        group_name = "scatter_element"
        ref_meshes = cmds.duplicate(working_meshes)
        ref_mesh_group = cmds.group(ref_meshes, name="reference_group")

        # Set up list to be grouped later
        all_mesh_groups = []

        # Actual array loop
        copies = self.copies_input.value()
        x_enabled = self.x_enable_checkbox.isChecked()
        y_enabled = self.y_enable_checkbox.isChecked()
        z_enabled = self.z_enable_checkbox.isChecked()
        x_width = self.x_width_input.value()
        y_width = self.y_width_input.value()
        z_width = self.z_width_input.value()

        should_center = self.center_checkbox.isChecked()
        centering = 0.5 if should_center else 0

        for element_index in range(copies):
            # Create new group
            new_mesh_group = cmds.duplicate(ref_mesh_group,
                                            name=group_name)
            all_mesh_groups.append(new_mesh_group[0])

            # Move group to proper location in array
            cmds.select(new_mesh_group[0], r=True)
            x_coord = (random.random()-centering)*x_width if x_enabled else 0
            y_coord = (random.random()-centering)*y_width if y_enabled else 0
            z_coord = (random.random()-centering)*z_width if z_enabled else 0
            cmds.move(x_coord, y_coord, z_coord, r=True)

        # Cleanup (group all groups, delete reference group)
        cmds.group(all_mesh_groups, name=final_name)
        cmds.select(clear=True)
        cmds.select(ref_mesh_group)
        cmds.delete()

    def reset_to_defaults(self):
        self.x_enable_checkbox.setCheckState(self.default_x_enabled)
        self.y_enable_checkbox.setCheckState(self.default_y_enabled)
        self.z_enable_checkbox.setCheckState(self.default_z_enabled)
        self.copies_input.setValue(self.default_copies)
        self.x_width_input.setValue(self.default_x_width)
        self.y_width_input.setValue(self.default_y_width)
        self.z_width_input.setValue(self.default_z_width)
        self.center_checkbox.setCheckState(self.default_center_enabled)

import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class LinearArray():

    def __init__(self):
        super().__init__()

        # Parameter defaults
        self.default_x_enabled = QtCore.Qt.CheckState.Checked
        self.default_x_copies = 3
        self.default_x_spacing = 3.0
        self.default_y_enabled = QtCore.Qt.CheckState.Checked
        self.default_y_copies = 3
        self.default_y_spacing = 3.0
        self.default_z_enabled = QtCore.Qt.CheckState.Checked
        self.default_z_copies = 3
        self.default_z_spacing = 3.0
        self.default_center_enabled = QtCore.Qt.CheckState.Checked

        # Main attributes
        self.submenu = self.make_submenu()
        self.reset_to_defaults()
        self.name = "Linear"

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_layout = QtWidgets.QVBoxLayout()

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
        self.x_copies_input.setRange(1, 1000)
        copies_row.addWidget(self.x_copies_input)
        self.y_copies_input = QtWidgets.QSpinBox()
        self.y_copies_input.setRange(1, 1000)
        copies_row.addWidget(self.y_copies_input)
        self.z_copies_input = QtWidgets.QSpinBox()
        self.z_copies_input.setRange(1, 1000)
        copies_row.addWidget(self.z_copies_input)
        submenu_layout.addWidget(copies_row_label)
        submenu_layout.addLayout(copies_row)

        submenu_layout.addSpacing(10)
        spacing_row_label = QtWidgets.QLabel("Spacing per axis")
        spacing_row = QtWidgets.QHBoxLayout()
        self.x_spacing_input = QtWidgets.QDoubleSpinBox()
        self.x_spacing_input.setRange(0.1, 1000)
        spacing_row.addWidget(self.x_spacing_input)
        self.y_spacing_input = QtWidgets.QDoubleSpinBox()
        self.y_spacing_input.setRange(0.1, 1000)
        spacing_row.addWidget(self.y_spacing_input)
        self.z_spacing_input = QtWidgets.QDoubleSpinBox()
        self.z_spacing_input.setRange(0.1, 1000)
        spacing_row.addWidget(self.z_spacing_input)
        submenu_layout.addWidget(spacing_row_label)
        submenu_layout.addLayout(spacing_row)

        submenu_layout.addSpacing(10)
        self.center_checkbox = QtWidgets.QCheckBox(
            "Center array around original mesh")
        submenu_layout.addWidget(self.center_checkbox)

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Linear Array Parameters")
        submenu_group_box.setLayout(submenu_layout)

        return submenu_group_box

    def get_submenu(self):
        return self.submenu

    def get_name(self):
        return self.name

    def create_array(self, working_meshes, final_name):
        # Create linear array
        # INPUT: working mesh list, final group name

        # Determine copies on each axis based on enabled checkboxes
        x_range = self.x_copies_input.value()\
            if self.x_enable_checkbox.isChecked() else 1
        y_range = self.y_copies_input.value()\
            if self.y_enable_checkbox.isChecked() else 1
        z_range = self.z_copies_input.value()\
            if self.z_enable_checkbox.isChecked() else 1

        # Duplicate working meshes and group into reference group
        # Preserves relative transforms of original meshes
        group_name = "linear_element"
        ref_meshes = cmds.duplicate(working_meshes)
        ref_mesh_group = cmds.group(ref_meshes, name="reference_group")

        # Set up list to be grouped later
        all_mesh_groups = []

        # Actual array loop
        x_spacing = self.x_spacing_input.value()
        y_spacing = self.y_spacing_input.value()
        z_spacing = self.z_spacing_input.value()

        should_center = self.center_checkbox.isChecked()
        x_centering = x_spacing*(x_range-1)/2 if should_center else 0
        y_centering = y_spacing*(y_range-1)/2 if should_center else 0
        z_centering = z_spacing*(z_range-1)/2 if should_center else 0

        for x_index in range(x_range):
            for y_index in range(y_range):
                for z_index in range(z_range):
                    # Create new group
                    new_mesh_group = cmds.duplicate(ref_mesh_group,
                                                    name=group_name)
                    all_mesh_groups.append(new_mesh_group[0])

                    # Move group to proper location in array
                    cmds.select(new_mesh_group[0], r=True)
                    x_coord = x_spacing*x_index - x_centering
                    y_coord = y_spacing*y_index - y_centering
                    z_coord = z_spacing*z_index - z_centering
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
        self.x_copies_input.setValue(self.default_x_copies)
        self.y_copies_input.setValue(self.default_y_copies)
        self.z_copies_input.setValue(self.default_z_copies)
        self.x_spacing_input.setValue(self.default_x_spacing)
        self.y_spacing_input.setValue(self.default_y_spacing)
        self.z_spacing_input.setValue(self.default_z_spacing)
        self.center_checkbox.setCheckState(self.default_center_enabled)

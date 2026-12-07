import maya.cmds as cmds
import math

from PySide2 import QtWidgets, QtCore


class RadialArray():

    def __init__(self):
        super().__init__()

        # Parameter defaults
        self.default_rotation_enabled = QtCore.Qt.CheckState.Unchecked
        self.default_copies = 8
        self.default_radius = 4.0

        # Main attributes
        self.submenu = self.make_submenu()
        self.reset_to_defaults()
        self.name = "Radial"

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_layout = QtWidgets.QFormLayout()

        # Features here
        self.rotation_checkbox = QtWidgets.QCheckBox()
        self.rotation_label = QtWidgets.QLabel("Preserve absolute rotation")
        submenu_layout.addRow(self.rotation_label, self.rotation_checkbox)

        self.copies_input = QtWidgets.QSpinBox()
        self.copies_input.setRange(1, 1000)
        self.copies_label = QtWidgets.QLabel("Copies around circle")
        submenu_layout.addRow(self.copies_label, self.copies_input)

        self.radius_input = QtWidgets.QDoubleSpinBox()
        self.radius_input.setRange(0.1, 1000)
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

        # Duplicate working meshes and group into reference group
        # Preserves relative transforms of original meshes
        group_name = "radial_element"
        ref_meshes = cmds.duplicate(working_meshes)
        ref_mesh_group = cmds.group(ref_meshes, name="reference_group")

        # Set up list to be grouped later
        all_mesh_groups = []

        # Actual array loop
        copies = self.copies_input.value()
        radius = self.radius_input.value()
        angle = 360/copies

        for element_index in range(copies):
            # Create new group
            new_mesh_group = cmds.duplicate(ref_mesh_group,
                                            name=group_name)
            all_mesh_groups.append(new_mesh_group[0])

            # Move group to proper location in array
            cmds.select(new_mesh_group[0], r=True)
            current_angle = angle*element_index
            x_coord, y_coord, z_coord =\
                (radius * math.cos(math.radians(current_angle)),
                 0,
                 radius * math.sin(math.radians(current_angle)))

            cmds.move(x_coord, y_coord, z_coord, r=True)
            if not self.rotation_checkbox.isChecked():
                cmds.rotate(0, -current_angle, 0)

        # Cleanup (group all groups, delete reference group)
        cmds.group(all_mesh_groups, name=final_name)
        cmds.select(clear=True)
        cmds.select(ref_mesh_group)
        cmds.delete()

    def reset_to_defaults(self):
        self.rotation_checkbox.setCheckState(self.default_rotation_enabled)
        self.copies_input.setValue(self.default_copies)
        self.radius_input.setValue(self.default_radius)

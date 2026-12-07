import maya.cmds as cmds

from PySide2 import QtWidgets, QtCore


class CurveArray():

    def __init__(self):
        super().__init__()

        # Default parameters
        self.default_copies = 15
        self.default_spacing = 0.2
        self.default_a = 0
        self.default_b = -2
        self.default_c = 2
        self.default_d = 2
        self.default_e = 2

        # Main attributes
        self.submenu = self.make_submenu()
        self.reset_to_defaults()
        self.name = "Curve"

    def make_submenu(self):
        # Return submenu for display
        # Called by main GUI
        submenu_layout = QtWidgets.QFormLayout()

        # Features here
        self.copies_input = QtWidgets.QSpinBox()
        self.copies_input.setRange(1, 1000)
        self.copies_label = QtWidgets.QLabel("Copies on curve")
        submenu_layout.addRow(self.copies_label, self.copies_input)

        self.spacing_input = QtWidgets.QDoubleSpinBox()
        self.spacing_input.setRange(0.1, 1000.0)
        self.spacing_label = QtWidgets.QLabel("Spacing between copies")
        submenu_layout.addRow(self.spacing_label, self.spacing_input)

        submenu_layout.addItem(QtWidgets.QSpacerItem(1, 20))
        self.polynomial_label_1 =\
            QtWidgets.QLabel("Coefficient settings")
        self.polynomial_label_2 = QtWidgets.QLabel(
            "(Ax^4 + Bx^3 + Cx^2 + Dx + E)")
        submenu_layout.addRow(self.polynomial_label_1)
        submenu_layout.addRow(self.polynomial_label_2)
        submenu_layout.addItem(QtWidgets.QSpacerItem(1, 5))

        self.a_input = QtWidgets.QDoubleSpinBox()
        self.a_input.setRange(-1000, 1000)
        self.a_label = QtWidgets.QLabel("A")
        submenu_layout.addRow(self.a_label, self.a_input)

        self.b_input = QtWidgets.QDoubleSpinBox()
        self.b_input.setRange(-1000, 1000)
        self.b_label = QtWidgets.QLabel("B")
        submenu_layout.addRow(self.b_label, self.b_input)

        self.c_input = QtWidgets.QDoubleSpinBox()
        self.c_input.setRange(-1000, 1000)
        self.c_label = QtWidgets.QLabel("C")
        submenu_layout.addRow(self.c_label, self.c_input)

        self.d_input = QtWidgets.QDoubleSpinBox()
        self.d_input.setRange(-1000, 1000)
        self.d_label = QtWidgets.QLabel("D")
        submenu_layout.addRow(self.d_label, self.d_input)

        self.e_input = QtWidgets.QDoubleSpinBox()
        self.e_input.setRange(-1000, 1000)
        self.e_label = QtWidgets.QLabel("E")
        submenu_layout.addRow(self.e_label, self.e_input)

        # Nest within groupbox
        submenu_group_box = QtWidgets.QGroupBox("Curve Array Parameters")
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
        group_name = "curve_element"
        ref_meshes = cmds.duplicate(working_meshes)
        ref_mesh_group = cmds.group(ref_meshes, name="reference_group")

        # Set up list to be grouped later
        all_mesh_groups = []

        # Actual array loop
        copies = self.copies_input.value()
        spacing = self.spacing_input.value()
        a = self.a_input.value()
        b = self.b_input.value()
        c = self.c_input.value()
        d = self.d_input.value()
        e = self.e_input.value()

        for element_index in range(copies):
            # Create new group
            new_mesh_group = cmds.duplicate(ref_mesh_group,
                                            name=group_name)
            all_mesh_groups.append(new_mesh_group[0])

            # Move group to proper location in array
            cmds.select(new_mesh_group[0], r=True)
            coord1 = spacing*element_index
            coord2 = a*coord1**4 + b*coord1**3 + c*coord1**2 + d*coord1 + e

            cmds.move(coord1, 0, coord2, r=True)

        # Cleanup (group all groups, delete reference group)
        cmds.group(all_mesh_groups, name=final_name)
        cmds.select(clear=True)
        cmds.select(ref_mesh_group)
        cmds.delete()

    def reset_to_defaults(self):
        self.copies_input.setValue(self.default_copies)
        self.spacing_input.setValue(self.default_spacing)
        self.a_input.setValue(self.default_a)
        self.b_input.setValue(self.default_b)
        self.c_input.setValue(self.default_c)
        self.d_input.setValue(self.default_d)
        self.e_input.setValue(self.default_e)

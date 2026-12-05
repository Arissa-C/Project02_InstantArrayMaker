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
        self.x_enabled = True
        self.x_copies = 3
        self.x_spacing = 3
        self.y_enabled = True
        self.y_copies = 3
        self.y_spacing = 3
        self.z_enabled = True
        self.z_copies = 3
        self.z_spacing = 3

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

    def create_array(self, working_meshes):
        # Create linear array
        # INPUT: working meshes
        #
        # Loop based on number
        # If x/y/z checkbox not enabled, loop only once in x/y/z
        #   Loop ranges default to 0
        #   Otherwise, ranges are based on xyz copies
        #   Use conditional expressions?
        #   x_range = x_copies if x_enabled else 0
        #
        # Group working meshes to preserve relative transformations
        # This group is the one that will be duplicated
        #
        # For X (loop w/ range of copies)
        #   For Y (loop w/ range of copies)
        #       For Z (loop w/ range of copies)
        #           Coords based on xyz spacing*loop index
        #           Duplicate working mesh group
        #           Move to coords
        x_range = self.x_copies if self.x_enabled else 0
        y_range = self.y_copies if self.y_enabled else 0
        z_range = self.z_copies if self.z_enabled else 0

        group_name = "TEST_PLACEHOLDER"
        meshes = cmds.duplicate(working_meshes)
        mesh_group = cmds.group(meshes, name="initial_group")

        for x in range(x_range):
            for y in range(y_range):
                for z in range(z_range):
                    x_coord, y_coord, z_coord = (self.x_spacing*x,
                                                 self.y_spacing*y,
                                                 self.z_spacing*z)
                    new_mesh_group = cmds.duplicate(mesh_group,
                                                    name=group_name)
                    cmds.select(new_mesh_group[0], r=True)
                    cmds.move(x_coord, y_coord, z_coord, r=True)

        cmds.select(clear=True)
        cmds.select(mesh_group)
        cmds.delete()

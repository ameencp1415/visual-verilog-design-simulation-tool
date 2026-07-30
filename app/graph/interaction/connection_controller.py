"""
Connection interaction controller.
"""

from PySide6.QtCore import QObject

from app.graph.connections import ConnectionItem
from app.graph.connections.temporary_connection import (
    TemporaryConnection,
)

from app.graph.interaction.drag_wire import DragWire
from app.graph.interaction.hit_test import HitTest

from app.graph.models import ConnectionModel


class ConnectionController(QObject):
    """
    Handles creation of graph connections.

    Creates:
    - ConnectionModel (logical connection)
    - ConnectionItem (visual wire)
    """

    def __init__(
        self,
        scene
    ):

        super().__init__()

        self.scene = scene

        self.drag = DragWire()

        self.temp_wire = TemporaryConnection()

        self.scene.addItem(
            self.temp_wire
        )

        self.temp_wire.hide()

    # --------------------------------------------------

    def mouse_press(
        self,
        scene_pos
    ):

        port = HitTest.port_at(
            self.scene,
            scene_pos,
        )

        if port is None:

            return False


        self.drag.begin(
            port
        )


        self.temp_wire.show()


        self.temp_wire.set_points(
            port.center_scene_position,
            scene_pos,
        )


        return True

    # --------------------------------------------------

    def mouse_move(
        self,
        scene_pos
    ):

        if not self.drag.active:

            return


        self.temp_wire.set_points(
            self.drag.start_port.center_scene_position,
            scene_pos,
        )

    # --------------------------------------------------

    def mouse_release(
        self,
        scene_pos
    ):

        if not self.drag.active:

            return False


        end_port = HitTest.port_at(
            self.scene,
            scene_pos,
        )


        self.temp_wire.hide()


        if (
            end_port is None
            or end_port == self.drag.start_port
        ):

            self.drag.finish()

            return True


        connection = ConnectionModel(
            self.drag.start_port.port_model,
            end_port.port_model,
        )


        if not connection.is_valid():

            self.drag.finish()

            return True


        #
        # Add logical connection
        #

        self.scene.graph_model.add_connection(
            connection
        )


        #
        # Create visual connection
        #

        wire = ConnectionItem(
            connection,
            self.drag.start_port,
            end_port,
        )


        self.scene.addItem(
            wire
        )


        self.drag.finish()

        return True
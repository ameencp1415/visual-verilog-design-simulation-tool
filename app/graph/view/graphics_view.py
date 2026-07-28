"""
graphics_view.py

Graphics view for the graph editor.
"""

import json

from PySide6.QtCore import Qt
from PySide6.QtGui import (
    QDragEnterEvent,
    QDropEvent,
    QKeyEvent,
    QMouseEvent,
    QWheelEvent,
)
from PySide6.QtWidgets import QGraphicsView

from app.graph.interaction.connection_controller import ConnectionController


class GraphicsView(QGraphicsView):

    MIME_TYPE = "application/x-verilog-module"

    def __init__(self, scene, canvas):
        super().__init__(scene)

        self.canvas = canvas

        self.controller = ConnectionController(scene)

        self.setDragMode(QGraphicsView.RubberBandDrag)

        self.setTransformationAnchor(
            QGraphicsView.AnchorUnderMouse
        )

        self.setResizeAnchor(
            QGraphicsView.AnchorUnderMouse
        )

        self.setAcceptDrops(True)

    # --------------------------------------------------
    # Drag & Drop
    # --------------------------------------------------

    def dragEnterEvent(self, event):

        if event.mimeData().hasFormat(self.MIME_TYPE):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dragMoveEvent(self, event):

        if event.mimeData().hasFormat(self.MIME_TYPE):
            event.acceptProposedAction()
        else:
            event.ignore()

    def dropEvent(self, event):

        if not event.mimeData().hasFormat(self.MIME_TYPE):
            event.ignore()
            return

        payload = json.loads(
            bytes(
                event.mimeData().data(
                    self.MIME_TYPE
                )
            ).decode()
        )

        scene_pos = self.mapToScene(
            event.position().toPoint()
        )

        self.canvas.create_module_node(
            payload["name"],
            scene_pos.x(),
            scene_pos.y(),
        )

        event.acceptProposedAction()

    # --------------------------------------------------
    # Keyboard
    # --------------------------------------------------

    def keyPressEvent(self, event):

        if event.key() == Qt.Key_Delete:

            self.canvas.delete_selected()

            event.accept()

            return

        super().keyPressEvent(event)

    # --------------------------------------------------
    # Mouse
    # --------------------------------------------------

    def mousePressEvent(self, event):

        scene_pos = self.mapToScene(
            event.position().toPoint()
        )

        handled = self.controller.mouse_press(scene_pos)

        if not handled:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event):

        scene_pos = self.mapToScene(
            event.position().toPoint()
        )

        self.controller.mouse_move(scene_pos)

        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event):

        scene_pos = self.mapToScene(
            event.position().toPoint()
        )

        handled = self.controller.mouse_release(scene_pos)

        if not handled:
            super().mouseReleaseEvent(event)

    # --------------------------------------------------
    # Zoom
    # --------------------------------------------------

    def wheelEvent(self, event):

        factor = 1.15

        if event.angleDelta().y() > 0:
            self.scale(factor, factor)
        else:
            self.scale(1 / factor, 1 / factor)
"""
graphics_view.py

Graphics view for the graph editor.
"""

from PySide6.QtCore import Qt
from PySide6.QtGui import QKeyEvent, QMouseEvent, QWheelEvent
from PySide6.QtWidgets import QGraphicsView

from app.graph.interaction.connection_controller import ConnectionController


class GraphicsView(QGraphicsView):

    def __init__(self, scene):
        super().__init__(scene)

        self.controller = ConnectionController(scene)

        self.setDragMode(QGraphicsView.RubberBandDrag)
        self.setTransformationAnchor(QGraphicsView.AnchorUnderMouse)
        self.setResizeAnchor(QGraphicsView.AnchorUnderMouse)

    # --------------------------------------------------
    # Keyboard
    # --------------------------------------------------

    def keyPressEvent(self, event: QKeyEvent):

        if event.key() == Qt.Key_Delete:

            for item in list(self.scene().selectedItems()):
                self.scene().removeItem(item)

            event.accept()
            return

        super().keyPressEvent(event)

    # --------------------------------------------------
    # Mouse
    # --------------------------------------------------

    def mousePressEvent(self, event: QMouseEvent):

        scene_pos = self.mapToScene(event.position().toPoint())

        handled = self.controller.mouse_press(scene_pos)

        if not handled:
            super().mousePressEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent):

        scene_pos = self.mapToScene(event.position().toPoint())

        self.controller.mouse_move(scene_pos)

        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent):

        scene_pos = self.mapToScene(event.position().toPoint())

        handled = self.controller.mouse_release(scene_pos)

        if not handled:
            super().mouseReleaseEvent(event)

    # --------------------------------------------------
    # Zoom
    # --------------------------------------------------

    def wheelEvent(self, event: QWheelEvent):

        factor = 1.15

        if event.angleDelta().y() > 0:
            self.scale(factor, factor)
        else:
            self.scale(1 / factor, 1 / factor)
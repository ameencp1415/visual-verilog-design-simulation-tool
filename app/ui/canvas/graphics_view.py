from PySide6.QtCore import Qt
from PySide6.QtGui import QPainter
from PySide6.QtWidgets import QGraphicsView


class GraphicsView(QGraphicsView):

    MIME_TYPE = "application/x-verilog-module"

    def __init__(self, scene, parent=None):

        super().__init__(scene, parent)

        self.setRenderHint(QPainter.Antialiasing)

        self.setDragMode(
            QGraphicsView.ScrollHandDrag
        )

        self.setTransformationAnchor(
            QGraphicsView.AnchorUnderMouse
        )

        self.setViewportUpdateMode(
            QGraphicsView.FullViewportUpdate
        )

        self.setAcceptDrops(True)

    # --------------------------------------------------

    def wheelEvent(self, event):

        zoom = 1.15

        if event.angleDelta().y() > 0:

            self.scale(
                zoom,
                zoom
            )

        else:

            self.scale(
                1 / zoom,
                1 / zoom
            )

    # --------------------------------------------------

    def dragEnterEvent(self, event):

        if event.mimeData().hasFormat(
            self.MIME_TYPE
        ):

            event.acceptProposedAction()

        else:

            event.ignore()

    # --------------------------------------------------

    def dragMoveEvent(self, event):

        if event.mimeData().hasFormat(
            self.MIME_TYPE
        ):

            event.acceptProposedAction()

        else:

            event.ignore()

    # --------------------------------------------------

    def dropEvent(self, event):

        if not event.mimeData().hasFormat(
            self.MIME_TYPE
        ):

            event.ignore()

            return

        module_name = bytes(
            event.mimeData().data(
                self.MIME_TYPE
            )
        ).decode()

        scene_pos = self.mapToScene(
            event.position().toPoint()
        )

        if self.parent() is not None:

            self.parent().drop_module(

                module_name,

                scene_pos.x(),

                scene_pos.y()

            )

        event.acceptProposedAction()
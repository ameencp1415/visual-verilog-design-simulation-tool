"""
Undo command for deleting one or more nodes.
"""

from PySide6.QtGui import QUndoCommand


class DeleteNodeCommand(QUndoCommand):
    """
    Undoable command that deletes one or more nodes.

    Keeps both the GraphicsScene and GraphDocument synchronized.
    """

    def __init__(self, scene, items):
        super().__init__("Delete Node")

        self.scene = scene
        self.items = list(items)

    # ---------------------------------------------------------

    def redo(self):

        for item in self.items:

            if item.scene() is None:
                continue

            # Remove from GraphDocument
            if hasattr(item, "node_model"):
                self.scene.graph_document.remove_node(
                    item.node_model
                )

            # Remove from Scene
            self.scene.removeItem(item)

    # ---------------------------------------------------------

    def undo(self):

        for item in self.items:

            if item.scene() is not None:
                continue

            # Restore Scene
            self.scene.addItem(item)

            # Restore GraphDocument
            if hasattr(item, "node_model"):
                self.scene.graph_document.add_node(
                    item.node_model
                )
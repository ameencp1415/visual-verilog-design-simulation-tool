"""
Undo command for adding a node.
"""

from PySide6.QtGui import QUndoCommand


class AddNodeCommand(QUndoCommand):
    """
    Undoable command that adds a node to the scene.
    """

    def __init__(self, scene, node_item):
        super().__init__("Add Node")

        self.scene = scene
        self.node_item = node_item

    def redo(self):
        if self.node_item.scene() is None:
            self.scene.addItem(self.node_item)

    def undo(self):
        if self.node_item.scene() is not None:
            self.scene.removeItem(self.node_item)
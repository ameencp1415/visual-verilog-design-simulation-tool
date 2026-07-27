"""
Undo command for deleting one or more nodes.
"""

from PySide6.QtGui import QUndoCommand


class DeleteNodeCommand(QUndoCommand):
    """
    Undoable command that deletes one or more nodes.
    """

    def __init__(self, scene, items):
        super().__init__("Delete Node")

        self.scene = scene
        self.items = list(items)

    def redo(self):

        for item in self.items:

            if item.scene() is not None:
                self.scene.removeItem(item)

    def undo(self):

        for item in self.items:

            if item.scene() is None:
                self.scene.addItem(item)
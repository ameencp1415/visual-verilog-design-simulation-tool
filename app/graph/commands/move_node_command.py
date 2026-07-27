"""
Undo command for moving a node.
"""

from PySide6.QtCore import QPointF
from PySide6.QtGui import QUndoCommand


class MoveNodeCommand(QUndoCommand):
    """
    Undoable command that moves a node.
    """

    def __init__(self, node_item, old_position: QPointF, new_position: QPointF):
        super().__init__("Move Node")

        self.node_item = node_item
        self.old_position = QPointF(old_position)
        self.new_position = QPointF(new_position)

    def redo(self):
        self.node_item.setPos(self.new_position)

    def undo(self):
        self.node_item.setPos(self.old_position)
"""
Hit testing utilities for graph interaction.
"""

from __future__ import annotations

from app.graph.ports import PortItem


class HitTest:
    """
    Utility class for locating graphics items.
    """

    @staticmethod
    def port_at(scene, scene_pos):
        """
        Return the PortItem under the given scene position.
        """

        for item in scene.items(scene_pos):

            if isinstance(item, PortItem):
                return item

        return None
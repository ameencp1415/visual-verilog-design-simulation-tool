"""
status_bar.py

Application status bar.
"""

from PySide6.QtWidgets import QLabel, QStatusBar


class AppStatusBar(QStatusBar):
    """
    Main application status bar.
    """

    def __init__(self, parent=None):
        super().__init__(parent)

        self._create_widgets()

    def _create_widgets(self):
        """
        Create status bar widgets.
        """

        self.status_label = QLabel("Ready")

        self.addWidget(self.status_label, 1)

    def set_message(self, message: str):
        """
        Update the status message.
        """

        self.status_label.setText(message)

    def reset(self):
        """
        Reset to default status.
        """

        self.status_label.setText("Ready")
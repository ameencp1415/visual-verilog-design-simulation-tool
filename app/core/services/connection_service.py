from app.hdl.models.connection_model import ConnectionModel


class ConnectionService:
    """
    Handles logical wire creation.

    This service is independent of the GUI.
    It stores only circuit connectivity.
    """

    def __init__(self):

        self._connections = []

    # -------------------------------------------------

    def add_connection(

        self,

        source_instance,

        source_port,

        target_instance,

        target_port

    ):

        connection = ConnectionModel(

            source_instance=source_instance,

            source_port=source_port,

            target_instance=target_instance,

            target_port=target_port

        )

        self._connections.append(

            connection

        )

        return connection

    # -------------------------------------------------

    def remove_connection(

        self,

        connection

    ):

        if connection in self._connections:

            self._connections.remove(

                connection

            )

    # -------------------------------------------------

    def clear(self):

        self._connections.clear()

    # -------------------------------------------------

    def get_connections(self):

        return list(

            self._connections

        )

    # -------------------------------------------------

    def connection_count(self):

        return len(

            self._connections

        )

    # -------------------------------------------------

    def has_connection(

        self,

        source_instance,

        source_port,

        target_instance,

        target_port

    ):

        for connection in self._connections:

            if (

                connection.source_instance == source_instance

                and

                connection.source_port == source_port

                and

                connection.target_instance == target_instance

                and

                connection.target_port == target_port

            ):

                return True

        return False
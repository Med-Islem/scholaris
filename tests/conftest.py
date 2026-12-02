import pytest

from scholaris.db.connection import get_connection, init_db


@pytest.fixture
def conn():
    """A fresh in-memory database, created before and closed after each test."""
    connection = get_connection(":memory:")
    init_db(connection)
    yield connection
    connection.close()
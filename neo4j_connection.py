"""
neo4j_connection.py
-------------------
Thin driver factory for Neo4j connections.

Usage (from another module or notebook):
    from neo4j_connection import get_driver
    driver = get_driver()
    with driver.session() as session:
        session.run("RETURN 1")
    driver.close()

Reads credentials from .env in the same directory as this file.
Accepts both naming conventions so the .env works with either format:

    NEO4J_URI       (or connection_uri)  -- bolt or neo4j+s URI
    NEO4J_USERNAME  (or username)        -- database username (default: neo4j)
    NEO4J_PASSWORD  (or password)        -- database password
"""

import os
from pathlib import Path
from dotenv import load_dotenv
from neo4j import GraphDatabase

# Load .env from the project root (same directory as this file), regardless
# of what the notebook's working directory is.
_HERE = Path(__file__).parent
load_dotenv(dotenv_path=_HERE / ".env", override=True)


def get_driver():
    """Create and return an authenticated Neo4j driver from environment variables.

    Accepts both NEO4J_URI / NEO4J_USERNAME / NEO4J_PASSWORD and the older
    connection_uri / username / password naming conventions.

    Returns:
        neo4j.GraphDatabase.Driver

    Raises:
        EnvironmentError: If the URI or password cannot be found.
    """
    uri = os.getenv("NEO4J_URI") or os.getenv("connection_uri", "")
    username = os.getenv("NEO4J_USERNAME") or os.getenv("username", "neo4j")
    password = os.getenv("NEO4J_PASSWORD") or os.getenv("password", "")

    if not uri or not password:
        raise EnvironmentError(
            "Missing Neo4j credentials. Set NEO4J_URI and NEO4J_PASSWORD "
            "(or connection_uri / password) in your .env file."
        )

    return GraphDatabase.driver(uri, auth=(username, password))

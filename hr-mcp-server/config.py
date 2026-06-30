"""Application configuration."""


class Settings:
    """Runtime settings for the HR MCP server."""

    qdrant_url: str = "http://localhost:6333"
    qdrant_collection: str = "hr_documents"

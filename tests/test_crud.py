"""
Unit tests for CRUD operations.

These tests validate business logic in isolation
without starting FastAPI or using a real database
or real external API.
"""

import pytest
from unittest.mock import MagicMock, AsyncMock

from app import crud
from app.models import Summary

# -------------------------------
# FIXTURE: Mock Database Session
# -------------------------------

@pytest.fixture
def mock_db():
    """
    Creates a fake database session using MagicMock.

    This avoids using a real PostgreSQL database
    while testing CRUD logic.
    """
    return MagicMock()


# -------------------------------
# TEST: Create Summary
# -------------------------------

@pytest.mark.asyncio
async def test_create_summary(mock_db, monkeypatch):
    """
    Tests the create_summary function.

    What this test ensures:
    - External API is called
    - Data is added to DB
    - Commit and refresh are executed
    """

    # Mock the external API call to avoid real HTTP request
    monkeypatch.setattr(
        "app.crud.fetch_summary",
        AsyncMock(return_value="Mock summary text")
    )

    # Input text for test
    text = "This is a long test sentence for summarization."

    # Call CRUD function
    result = await crud.create_summary(mock_db, text)

    # Assertions
    assert result.original_text == text
    assert result.summarized_text == "Mock summary text"

    # Ensure DB operations were called
    mock_db.add.assert_called_once()
    mock_db.commit.assert_called_once()
    mock_db.refresh.assert_called_once()


# -------------------------------
# TEST: Get Summary
# -------------------------------

def test_get_summary(mock_db):
    """
    Tests fetching a summary by ID.
    """

    # Fake database object
    fake_summary = Summary(
        id=1,
        original_text="Original text",
        summarized_text="Summary text"
    )

    # Configure mock query response
    mock_db.query.return_value.filter.return_value.first.return_value = fake_summary

    result = crud.get_summary(mock_db, 1)

    assert result.id == 1
    assert result.original_text == "Original text"


# -------------------------------
# TEST: Delete Summary
# -------------------------------

def test_delete_summary(mock_db):
    """
    Tests deleting a summary.
    """

    fake_summary = Summary(
        id=1,
        original_text="Original text",
        summarized_text="Summary text"
    )

    # Mock get_summary to return fake data
    mock_db.query.return_value.filter.return_value.first.return_value = fake_summary

    result = crud.delete_summary(mock_db, 1)

    # Assertions
    assert result == fake_summary
    mock_db.delete.assert_called_once()
    mock_db.commit.assert_called_once()

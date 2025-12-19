import pytest
from src.services import MockAIService

def test_mock_ai_service_returns_mock_docstring():
    service = MockAIService()
    docstring = service.generate_docstring("def test(): pass")
    assert "[MOCK]" in docstring

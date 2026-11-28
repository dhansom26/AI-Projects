from app.main import QueryRequest
import pytest
from pydantic import ValidationError

def test_query_request_accepts_question():
    request=QueryRequest(question="What is the policy?")
    assert request.question =="What is the policy?"

def test_query_request_rejects_short_question():
    with pytest.raises(ValidationError):
        QueryRequest(question="hi") 
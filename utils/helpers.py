"""Small helper functions shared by UI and API tests."""
import json
import uuid


def build_user() -> dict:
    """Return a brand-new unique user (so tests never clash with each other)."""
    unique = uuid.uuid4().hex[:8]
    return {
        "name": f"tester{unique}",
        "email": f"tester_{unique}@example.com",
        "password": "Test@12345",
        "title": "Mr",
        "birth_date": "10",
        "birth_month": "May",
        "birth_year": "1999",
        "firstname": "Test",
        "lastname": "User",
        "company": "QA Lab",
        "address1": "12 Test Street",
        "address2": "Near Park",
        "country": "India",
        "zipcode": "500001",
        "state": "Andhra Pradesh",
        "city": "Amalapuram",
        "mobile_number": "9876543210",
    }


def parse_response(response) -> dict:
    """Turn an API response into a dict.

    This site always answers with HTTP 200 and often labels the JSON as
    text/html, so we read the text ourselves with json.loads().
    The real result is inside body["responseCode"].
    """
    assert response.ok, f"HTTP error: {response.status}"
    return json.loads(response.text())


def price_to_int(text: str) -> int:
    """'Rs. 500' -> 500"""
    return int(text.replace("Rs.", "").strip())

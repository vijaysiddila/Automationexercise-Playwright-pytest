import pytest

from utils.helpers import parse_response

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_get_all_brands_list(api_context):
    body = parse_response(api_context.get("/api/brandsList"))
    assert body["responseCode"] == 200
    assert len(body["brands"]) > 0

    for one_brand in body["brands"]:
        assert "brand" in one_brand, f"This item has no 'brand' key: {one_brand}"


@pytest.mark.regression
def test_put_to_brands_list_not_supported(api_context):
    body = parse_response(api_context.put("/api/brandsList"))
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."

import pytest

from utils.helpers import parse_response

pytestmark = pytest.mark.api

NOT_SUPPORTED = "This request method is not supported."


@pytest.mark.smoke
def test_get_all_products_list(api_context):
    body = parse_response(api_context.get("/api/productsList"))
    assert body["responseCode"] == 200
    assert len(body["products"]) > 0


@pytest.mark.regression
def test_products_have_required_fields(api_context):
    body = parse_response(api_context.get("/api/productsList"))
    for product in body["products"]:
        for key in ("id", "name", "price", "brand", "category"):
            assert key in product, f"product {product.get('id')} is missing '{key}'"
        assert product["price"].startswith("Rs."), product["price"]
        assert "usertype" in product["category"]


@pytest.mark.regression
def test_post_to_products_list_not_supported(api_context):
    body = parse_response(api_context.post("/api/productsList"))
    assert body["responseCode"] == 405
    assert body["message"] == NOT_SUPPORTED


@pytest.mark.regression
@pytest.mark.known_bug
@pytest.mark.xfail(reason="BUG-001: errors are reported inside the JSON body, HTTP status is still 200", strict=False)
def test_error_response_uses_real_http_status_code(api_context):
    """Documents BUG-001 (see docs/BUG_LOG.md). Expected: HTTP 405. Site returns HTTP 200."""
    response = api_context.post("/api/productsList")
    assert response.status == 405


@pytest.mark.smoke
@pytest.mark.parametrize("term", ["top", "tshirt", "jeans"])
def test_search_product_returns_matches(api_context, term: str):
    body = parse_response(api_context.post("/api/searchProduct", form={"search_product": term}))
    assert body["responseCode"] == 200
    assert len(body["products"]) > 0


@pytest.mark.regression
def test_search_product_without_parameter(api_context):
    body = parse_response(api_context.post("/api/searchProduct"))
    assert body["responseCode"] == 400
    assert "search_product parameter is missing" in body["message"]


@pytest.mark.regression
def test_search_with_unknown_term_returns_empty_list(api_context):
    body = parse_response(api_context.post("/api/searchProduct", form={"search_product": "zzxxyyqq"}))
    assert body["responseCode"] == 200
    assert body["products"] == []

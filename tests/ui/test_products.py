import pytest
from playwright.sync_api import Page, expect

from pages.products_page import ProductsPage
from utils.helpers import parse_response


@pytest.mark.smoke
def test_products_page_lists_products(products_page: ProductsPage):
    assert products_page.product_cards.count() > 0
    expect(products_page.search_input).to_be_visible()


@pytest.mark.smoke
@pytest.mark.parametrize("term", ["top", "dress", "jeans"])
def test_search_returns_matching_products(products_page: ProductsPage, term: str):
    products_page.search(term)
    expect(products_page.heading).to_contain_text("Searched Products", ignore_case=True)

    # 1. at least one product is shown
    assert products_page.product_cards.count() > 0

    # 2. at least one product name contains the search word
    names = [n.lower() for n in products_page.product_names()]
    assert any(term in n for n in names), f"No result contains '{term}': {names}"


@pytest.mark.regression
def test_search_with_unknown_term_shows_no_products(products_page: ProductsPage):
    products_page.search("zzxxyyqq")
    expect(products_page.heading).to_contain_text("Searched Products", ignore_case=True)
    expect(products_page.product_cards).to_have_count(0)


@pytest.mark.regression
def test_product_details_page_shows_all_fields(products_page: ProductsPage, page: Page):
    products_page.open_product_details(2)  # 3rd product
    expect(page).to_have_url(lambda url: "/product_details/" in url)
    expect(products_page.details_name).to_be_visible()
    for label in ["Category:", "Rs.", "Availability:", "Condition:", "Brand:"]:
        expect(products_page.details_info).to_contain_text(label)


@pytest.mark.regression
def test_product_name_on_details_page_matches_list(products_page: ProductsPage):
    name_in_list = products_page.product_names()[0]
    products_page.open_product_details(0)
    expect(products_page.details_name).to_have_text(name_in_list)


@pytest.mark.regression
def test_category_filter_opens_category_page(products_page: ProductsPage, page: Page):
    products_page.choose_category("Women", "Tops")
    expect(page).to_have_url(lambda url: "/category_products/" in url)
    expect(products_page.heading).to_contain_text("Women - Tops Products", ignore_case=True)
    assert products_page.product_cards.count() > 0


@pytest.mark.regression
@pytest.mark.parametrize("brand", ["Polo", "H&M", "Biba"])
def test_brand_filter_opens_brand_page(products_page: ProductsPage, page: Page, brand: str):
    products_page.choose_brand(brand)
    expect(page).to_have_url(lambda url: "/brand_products/" in url)
    expect(products_page.heading).to_contain_text(f"Brand - {brand}", ignore_case=True)
    assert products_page.product_cards.count() > 0


@pytest.mark.regression
def test_ui_search_result_count_matches_api(api_context, products_page: ProductsPage):
    """API + UI together: both should find the same number of products."""
    api_body = parse_response(api_context.post("/api/searchProduct", form={"search_product": "top"}))
    products_page.search("top")
    expect(products_page.product_cards).to_have_count(len(api_body["products"]))

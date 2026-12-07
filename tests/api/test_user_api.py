import pytest

from utils.helpers import parse_response

pytestmark = pytest.mark.api


@pytest.mark.smoke
def test_create_account(api_context, user_data: dict):
    body = parse_response(api_context.post("/api/createAccount", form=user_data))
    assert body["responseCode"] == 201
    assert "created" in body["message"].lower()


@pytest.mark.regression
def test_create_account_with_existing_email_fails(api_context, new_user: dict):
    body = parse_response(api_context.post("/api/createAccount", form=new_user))
    assert body["responseCode"] == 400
    assert "exist" in body["message"].lower()


@pytest.mark.smoke
def test_verify_login_with_valid_details(api_context, new_user: dict):
    body = parse_response(
        api_context.post("/api/verifyLogin", form={"email": new_user["email"], "password": new_user["password"]})
    )
    assert body["responseCode"] == 200
    assert "exists" in body["message"].lower()


@pytest.mark.regression
def test_verify_login_with_wrong_password(api_context, new_user: dict):
    body = parse_response(
        api_context.post("/api/verifyLogin", form={"email": new_user["email"], "password": "WrongPassword@1"})
    )
    assert body["responseCode"] == 404
    assert "not found" in body["message"].lower()


@pytest.mark.regression
def test_verify_login_without_email(api_context):
    body = parse_response(api_context.post("/api/verifyLogin", form={"password": "Test@12345"}))
    assert body["responseCode"] == 400
    assert "missing" in body["message"].lower()


@pytest.mark.regression
def test_delete_to_verify_login_not_supported(api_context):
    body = parse_response(api_context.delete("/api/verifyLogin"))
    assert body["responseCode"] == 405


@pytest.mark.regression
def test_get_user_details_by_email(api_context, new_user: dict):
    body = parse_response(api_context.get("/api/getUserDetailByEmail", params={"email": new_user["email"]}))
    assert body["responseCode"] == 200
    assert body["user"]["email"] == new_user["email"]
    assert body["user"]["name"] == new_user["name"]


@pytest.mark.regression
def test_update_account_changes_city(api_context, new_user: dict):
    updated = {**new_user, "city": "Kakinada"}
    body = parse_response(api_context.put("/api/updateAccount", form=updated))
    assert body["responseCode"] == 200

    details = parse_response(api_context.get("/api/getUserDetailByEmail", params={"email": new_user["email"]}))
    assert details["user"]["city"] == "Kakinada"


@pytest.mark.regression
def test_deleted_account_cannot_login(api_context, new_user: dict):
    credentials = {"email": new_user["email"], "password": new_user["password"]}

    deleted = parse_response(api_context.delete("/api/deleteAccount", form=credentials))
    assert deleted["responseCode"] == 200

    login = parse_response(api_context.post("/api/verifyLogin", form=credentials))
    assert login["responseCode"] == 404

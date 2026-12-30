import pytest

from tests.conftest import API

ADMIN = f"{API}/admin"


def test_update_returns_the_saved_record(admin, catalog):
    response = admin.put(f"{ADMIN}/categories/{catalog['category']}", json={"name": "Riding gloves"})
    data = response.json()["data"]
    assert (data["name"], data["slug"]) == ("Riding gloves", "gloves")


@pytest.mark.parametrize(
    ("path", "body", "change"),
    [
        ("categories", {"name": "Boots", "slug": "boots"}, {"sort_order": 3}),
        ("testimonials", {"client_name": "Sara", "quote": "Good gloves"}, {"is_active": False}),
        ("gallery-images", {"url": "/uploads/a.jpg"}, {"caption": "Factory"}),
        ("content-blocks", {"page_key": "home", "block_key": "hero", "content": {"a": 1}}, {"content": {}}),
        ("settings", {"key": "brand", "value": {"name": "Aura"}}, {"value": {"name": "Aura Gear"}}),
    ],
)
def test_create_update_list_delete(admin, path, body, change):
    created = admin.post(f"{ADMIN}/{path}", json=body)
    assert created.status_code == 201, created.text
    url = f"{ADMIN}/{path}/{created.json()['data']['id']}"

    updated = admin.put(url, json=change).json()["data"]
    assert {key: updated[key] for key in body | change} == body | change
    assert admin.get(f"{ADMIN}/{path}").json()["data"]["items"] == [updated]

    assert admin.delete(url).json()["data"] == {"deleted": True}
    assert admin.delete(url).status_code == 404


def test_images_belong_to_a_category_or_product(admin, catalog):
    for path, link in (
        ("category-images", {"category_id": catalog["category"]}),
        ("product-images", {"product_id": catalog["product"]}),
    ):
        assert admin.post(f"{ADMIN}/{path}", json={"url": "/uploads/a.jpg", **link}).status_code == 201
        missing = {key: 999_999 for key in link}
        assert admin.post(f"{ADMIN}/{path}", json={"url": "/uploads/a.jpg", **missing}).status_code == 409


def test_deleting_a_category_deletes_what_is_inside(admin, catalog):
    admin.delete(f"{ADMIN}/categories/{catalog['category']}")
    assert admin.get(f"{ADMIN}/subcategories").json()["data"]["total"] == 0
    assert admin.get(f"{ADMIN}/products").json()["data"]["total"] == 0


def test_duplicate_slug_is_a_conflict(admin, catalog):
    response = admin.post(f"{ADMIN}/categories", json={"name": "Again", "slug": "gloves"})
    assert response.status_code == 409
    assert response.json()["error"]["code"] == "CONFLICT"


@pytest.mark.parametrize(
    "body",
    [{"status": "published"}, {"slug": "Not A Slug"}, {"name": "x" * 201}, {"name": None}],
)
def test_bad_product_changes_are_refused(admin, catalog, body):
    assert admin.put(f"{ADMIN}/products/{catalog['product']}", json=body).status_code == 422

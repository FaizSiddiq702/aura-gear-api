from tests.conftest import API

PRODUCTS = f"{API}/catalog/products"


def slugs(response):
    assert response.status_code == 200, response.text
    return [item["slug"] for item in response.json()["data"]["items"]]


def test_only_active_products_are_public(client, catalog):
    assert slugs(client.get(PRODUCTS)) == ["alpine-glove"]
    assert client.get(f"{PRODUCTS}/alpine-glove").status_code == 200
    assert client.get(f"{PRODUCTS}/next-season").status_code == 404


def test_hiding_a_category_hides_everything_in_it(client, admin, catalog):
    admin.put(f"{API}/admin/categories/{catalog['category']}", json={"is_active": False})
    assert slugs(client.get(f"{API}/catalog/categories")) == []
    assert slugs(client.get(f"{API}/catalog/categories/gloves/subcategories")) == []
    assert slugs(client.get(PRODUCTS)) == []
    assert client.get(f"{PRODUCTS}/alpine-glove").status_code == 404


def test_hiding_a_subcategory_hides_its_products(client, admin, catalog):
    admin.put(f"{API}/admin/subcategories/{catalog['subcategory']}", json={"is_active": False})
    assert slugs(client.get(f"{API}/catalog/categories")) == ["gloves"]
    assert slugs(client.get(PRODUCTS)) == []


def test_products_filter_by_category_subcategory_and_name(client, catalog):
    assert slugs(client.get(PRODUCTS, params={"category": "gloves"})) == ["alpine-glove"]
    assert slugs(client.get(PRODUCTS, params={"category": "boots"})) == []
    assert slugs(client.get(PRODUCTS, params={"category": "boots", "subcategory": "winter"})) == []
    assert slugs(client.get(PRODUCTS, params={"subcategory": "winter"})) == ["alpine-glove"]
    assert slugs(client.get(PRODUCTS, params={"q": "ALPINE"})) == ["alpine-glove"]
    assert slugs(client.get(PRODUCTS, params={"q": "%"})) == []


def test_pages_cover_every_product_once(client, admin, catalog):
    for n in range(4):
        body = {
            "subcategory_id": catalog["subcategory"],
            "name": f"P{n}",
            "slug": f"p-{n}",
            "status": "active",
        }
        admin.post(f"{API}/admin/products", json=body)
    seen = []
    for page in (1, 2, 3):
        response = client.get(PRODUCTS, params={"page": page, "page_size": 2})
        assert response.json()["data"]["total"] == 5
        seen += slugs(response)
    assert sorted(seen) == ["alpine-glove", "p-0", "p-1", "p-2", "p-3"]


def test_page_limits(client):
    for params in ({"page": 0}, {"page_size": 0}, {"page_size": 101}):
        assert client.get(PRODUCTS, params=params).status_code == 422

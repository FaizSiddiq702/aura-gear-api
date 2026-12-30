from tests.conftest import API

BODY = {"type": "sample", "contact_name": "Sara", "email": "sara@example.com", "meta": {"target_moq": 500}}


def test_visitor_sends_and_admin_handles_an_inquiry(client, admin, catalog):
    sent = client.post(f"{API}/inquiries", json={**BODY, "product_id": catalog["product"]})
    assert sent.status_code == 201
    receipt = sent.json()["data"]
    assert receipt == {"id": receipt["id"], "status": "new"}

    url = f"{API}/admin/inquiries/{receipt['id']}"
    assert admin.get(url).json()["data"]["meta"] == {"target_moq": 500}
    updated = admin.put(url, json={"status": "quoted", "notes": "Sent price list"}).json()["data"]
    assert (updated["status"], updated["notes"]) == ("quoted", "Sent price list")
    assert admin.put(url, json={"status": "lost"}).status_code == 422


def test_visitor_cannot_set_admin_fields(client, admin):
    sent = client.post(f"{API}/inquiries", json={**BODY, "status": "closed", "notes": "hi"})
    saved = admin.get(f"{API}/admin/inquiries/{sent.json()['data']['id']}").json()["data"]
    assert (saved["status"], saved["notes"]) == ("new", None)


def test_draft_and_missing_products_look_the_same(client, catalog):
    answers = [
        client.post(f"{API}/inquiries", json={**BODY, "product_id": product_id})
        for product_id in (catalog["draft"], 999_999)
    ]
    assert [a.status_code for a in answers] == [422, 422]
    assert answers[0].json() == answers[1].json()


def test_bad_email_is_refused(client):
    assert client.post(f"{API}/inquiries", json={**BODY, "email": "nope"}).status_code == 422


def test_product_with_inquiries_cannot_be_deleted(client, admin, catalog):
    client.post(f"{API}/inquiries", json={**BODY, "product_id": catalog["product"]})
    assert admin.delete(f"{API}/admin/products/{catalog['product']}").status_code == 409
    archived = admin.put(f"{API}/admin/products/{catalog['product']}", json={"status": "archived"})
    assert archived.status_code == 200

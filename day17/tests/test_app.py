from app import app


def ask(question):
    return app.test_client().post("/api/ask", json={"question": question})


def test_pages_open():
    client = app.test_client()
    assert client.get("/").status_code == 200
    assert client.get("/health").get_json() == {"status": "ok"}


def test_empty_question_is_refused():
    response = ask("   ")
    assert response.status_code == 400
    assert response.get_json()["answer"] == "Please type a question."


def test_long_question_is_refused():
    response = ask("a" * 301)
    assert response.status_code == 400
    assert response.get_json()["answer"] == "Please keep it under 300 letters."


def test_question_is_received():
    response = ask("When does the library open?")
    assert response.status_code == 200
    assert response.get_json() == {
        "ok": True,
        "answer": "Question received. Answers come next.",
        "source": "",
        "mode": "unknown",
    }


def test_wrong_json_is_refused():
    response = app.test_client().post("/api/ask", json=[1, 2])
    assert response.status_code == 400


def test_page_does_not_run_typed_code():
    page = app.test_client().post(
        "/", data={"question": "<script>alert(1)</script>"}
    )
    assert b"<script>" not in page.data

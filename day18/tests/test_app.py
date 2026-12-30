from app import app


def test_health_and_home_pages():
    client = app.test_client()
    assert client.get("/").status_code == 200
    assert client.get("/health").get_json() == {"status": "ok"}


def test_api_answers_from_the_faq():
    response = app.test_client().post(
        "/api/ask", json={"question": "When does the library open?"}
    )

    assert response.status_code == 200
    assert response.get_json() == {
        "ok": True,
        "answer": (
            "The library is open Monday to Saturday from 8:30 am to 6:00 pm. "
            "It is closed on Sundays and public holidays."
        ),
        "mode": "faq",
        "source": "Library timings",
    }


def test_api_answers_character_questions_from_the_faq():
    client = app.test_client()
    examples = [
        (
            "Who is Tony Stark?",
            "Tony Stark is a playboy and a genius.",
            "Tony Stark",
        ),
        (
            "Who is Captain America?",
            "Captain America is a warrior and a good Avenger who can lead "
            "the Avengers team.",
            "Captain America",
        ),
    ]

    for question, answer, source in examples:
        response = client.post("/api/ask", json={"question": question})

        assert response.status_code == 200
        assert response.get_json()["answer"] == answer
        assert response.get_json()["source"] == source


def test_api_rejects_an_empty_question():
    response = app.test_client().post("/api/ask", json={"question": "  "})

    assert response.status_code == 400
    assert response.get_json()["ok"] is False

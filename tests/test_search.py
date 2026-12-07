from fastapi.testclient import TestClient
from jobfeed.feed import load, search, is_fresher
from main import app

client = TestClient(app)
jobs = load()


def test_city_filter():
    results = search(jobs, city="Pune")
    assert results
    assert all(job["city"] == "Pune" for job in results)


def test_city_alias():
    assert search(jobs, city="Bangalore") == search(
        jobs, city="Bengaluru"
    )


def test_case_insensitive_search():
    assert search(jobs, city="PUNE", role_contains="ANALYST") == search(
        jobs, city="Pune", role_contains="analyst"
    )


def test_role_filter():
    results = search(jobs, role_contains="analyst")
    assert results
    assert all("analyst" in job["title"].lower() for job in results)


def test_fresher_filter():
    results = search(jobs)
    assert results
    assert all(is_fresher(job) for job in results)


def test_disable_fresher_filter():
    results = search(jobs, fresher_only=False)
    assert any(not is_fresher(job) for job in results)


def test_no_matching_jobs():
    assert search(jobs, city="UnknownCity123") == []


def test_newest_first():
    results = search(jobs)
    dates = [job["posted_on"] for job in results]
    assert dates == sorted(dates, reverse=True)


def test_health_endpoint():
    response = client.get("/")
    assert response.status_code == 200


def test_search_endpoint():
    response = client.get(
        "/jobs", params={"city": "Pune", "q": "analyst"}
    )
    assert response.status_code == 200
    assert response.json() == search(
        jobs, city="Pune", role_contains="analyst"
    )


def test_invalid_boolean_parameter():
    response = client.get("/jobs?fresher_only=invalid")
    assert response.status_code == 422
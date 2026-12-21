from fastapi.testclient import TestClient
from extract import extract_info
from ingest import ingest
from main import app

client = TestClient(app)


def test_extract_outage():
    info = extract_info("No power since morning, meter no: 77120")
    assert info["issue_type"] == "outage"
    assert info["urgency"] == 4
    assert info["meter_no"] == "77120"


def test_extract_urgent_meter():
    info = extract_info("Meter 48213 wrong reading. Very urgent!")
    assert info["issue_type"] == "meter"
    assert info["urgency"] == 4


def test_extract_no_meter_number():
    info = extract_info("Bill amount is too high")
    assert info["meter_no"] is None


def test_meter_number_with_words_in_between():
    info = extract_info("meter number is 3321, display blank")
    assert info["meter_no"] == "3321"


def test_long_number_not_truncated():
    assert extract_info("meter 12345678 is dead")["meter_no"] is None


def test_three_digit_meter_number_is_not_extracted():
    assert extract_info("meter 731 is dead")["meter_no"] is None


def test_kilometer_is_not_a_meter():
    assert extract_info("the pole is 2 kilometer away")["issue_type"] == "other"


def test_fire_substring_is_not_a_safety_keyword():
    assert extract_info("the old engine misfired")["issue_type"] == "other"


def test_safety_rule():
    info = extract_info("spark near the pole")
    assert info["issue_type"] == "safety"
    assert info["urgency"] == 5


def test_refund_asap_urgency_is_four():
    info = extract_info("Paid twice by mistake, need refund asap")
    assert info["urgency"] == 4


def test_thanks_needs_no_action():
    info = extract_info("Thanks for fixing this, all good now")
    assert info["urgency"] == 1


def test_thank_you_with_meter_keyword_needs_no_action():
    info = extract_info("Thanks, the meter display is working again")
    assert info["issue_type"] == "meter"
    assert info["urgency"] == 1


def test_api_flow():
    ingest()
    r = client.get("/api/results")
    assert r.status_code == 200
    assert len(r.json()) == 5

    r = client.get("/api/results/1")
    assert r.json()["meter_no"] == "48213"

    r = client.get("/api/results?issue_type=outage")
    assert len(r.json()) == 1

    assert client.get("/api/results/999").status_code == 404
    assert client.get("/api/results/abc").status_code == 422
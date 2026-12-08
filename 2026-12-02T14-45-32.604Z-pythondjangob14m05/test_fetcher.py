# https://open.er-api.com/v6/latest/USD


from fetcher import get_rate, convert, make_row

# Shaped like the real API response; the numbers are made up
SAMPLE = {"result": "success", "base_code": "USD", "rates": {"USD": 1, "BDT": 125.5}}


def test_get_rate():
    assert get_rate(SAMPLE, "BDT") == 125.5


def test_get_rate_lowercase():
    assert get_rate(SAMPLE, "bdt") == 125.5


def test_get_rate_unknown_currency():
    assert get_rate(SAMPLE, "XYZ") is None


def test_get_rate_empty_response():
    assert get_rate({}, "BDT") is None


def test_convert():
    assert convert(500, 125.5) == 62750.0


def test_convert_rounds_to_2_decimals():
    assert convert(100, 0.0081) == 0.81


def test_make_row():
    assert (
        make_row("2026-11-30 10:00:00", "USD-BDT", 125.5)
        == "2026-11-30 10:00:00,USD-BDT,125.5\n"
    )

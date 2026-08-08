from demo_toolkit.text import normalize_username, title_case


def test_normalize_username_lowercases_value():
    assert normalize_username("DemoUser") == "demouser"

def test_normalize_username_trims_whitespace():
    assert normalize_username(" DemoUser ") == "demouser

def test_title_case_collapses_whitespace():
    assert title_case("  github   engineer demo ") == "Github Engineer Demo"

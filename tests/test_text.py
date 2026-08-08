from demo_toolkit.text import normalize_username, title_case
from demo_toolkit.text import normalize_username, slugify, title_case


def test_normalize_username_lowercases_value():
    assert normalize_username("DemoUser") == "demouser"


def test_title_case_collapses_whitespace():
    assert title_case("  github   engineer demo ") == "Github Engineer Demo"

def test_slugify_converts_spaces_to_hyphens():
    assert slugify(" Hello World ") == "hello-world"

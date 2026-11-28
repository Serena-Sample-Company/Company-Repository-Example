from src.string_utils import slugify, truncate


def test_slugify_basic():
    assert slugify("Hello, World!") == "hello-world"


def test_slugify_strips_edges():
    assert slugify("  --Demo Task--  ") == "demo-task"


def test_truncate_short_text_unchanged():
    assert truncate("short", 10) == "short"


def test_truncate_long_text():
    assert truncate("a very long sentence", 10) == "a very ..."

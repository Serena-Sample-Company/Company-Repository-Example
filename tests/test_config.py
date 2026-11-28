from src.config import load_config


def test_defaults(monkeypatch):
    for key in ("WORKSPACE_NAME", "MAX_INDEX_FILES", "DEBUG"):
        monkeypatch.delenv(key, raising=False)
    cfg = load_config()
    assert cfg.workspace_name == "default"
    assert cfg.max_index_files == 100000
    assert cfg.debug is False


def test_overrides(monkeypatch):
    monkeypatch.setenv("WORKSPACE_NAME", "acme")
    monkeypatch.setenv("DEBUG", "true")
    cfg = load_config()
    assert cfg.workspace_name == "acme"
    assert cfg.debug is True

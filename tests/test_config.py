from app import config


def test_config_module_exists() -> None:
    assert config is not None

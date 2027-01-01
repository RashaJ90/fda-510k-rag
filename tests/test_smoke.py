import importlib


def test_packages_import():
    for name in ["ingest", "index", "retrieve", "generate", "eval", "api"]:
        importlib.import_module(f"src.{name}")

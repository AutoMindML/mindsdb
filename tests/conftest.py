from pathlib import Path

import pytest

KNOWN_FAILURES = Path(__file__).with_name("known_failures.txt")


def pytest_addoption(parser):
    parser.addoption("--runslow", action="store_true", default=False, help="run slow tests")


def pytest_configure(config):
    config.addinivalue_line("markers", "slow: mark test as slow to run")


def pytest_collection_modifyitems(config, items):
    lines = KNOWN_FAILURES.read_text().splitlines()
    known_failures = {line for line in lines if line and not line.startswith("#")}
    for item in items:
        # Match the exact ID. The --deselect option matches prefixes and also drops passing tests.
        if item.nodeid in known_failures:
            item.add_marker(pytest.mark.xfail(reason="listed in tests/known_failures.txt"))
    if config.getoption("--runslow"):
        # --runslow given in cli: do not skip slow tests
        return
    skip_slow = pytest.mark.skip(reason="need --runslow option to run")
    for item in items:
        if "slow" in item.keywords:
            item.add_marker(skip_slow)

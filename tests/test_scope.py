import pytest

from shared.config import config
from shared.scope import enforce_target_scope, is_authorized_target


@pytest.mark.parametrize(
    "target",
    [
        "localhost",
        "http://localhost:8080/health",
        "127.0.0.1",
        "http://127.0.0.1:8080/",
        "http://172.20.0.10:8080/search?q=test",
        "http://172.20.0.20:8080/WebGoat",
        "http://172.20.0.30/login.php",
    ],
)
def test_known_local_lab_hosts_are_allowed(target):
    assert is_authorized_target(target)
    enforce_target_scope(target)


@pytest.mark.parametrize(
    "target",
    [
        "https://localhost.attacker.example/",
        "https://attacker.example/localhost",
        "https://localhost@attacker.example/",
        "http://attacker.example/?next=127.0.0.1",
        "ftp://localhost/resource",
        "file:///etc/passwd",
        "http://localhost:99999/",
        "",
    ],
)
def test_scope_spoofing_and_invalid_targets_are_rejected(target):
    assert not is_authorized_target(target)
    with pytest.raises(ValueError):
        enforce_target_scope(target)


def test_configured_targets_are_allowed():
    for target in (config.LAB_TARGET_URL, config.WEBGOAT_URL, config.DVWA_URL):
        assert is_authorized_target(target)

"""Exact-host allowlist checks for the local penetration-testing lab."""
from urllib.parse import urlsplit

from shared.config import config


def _target_host(target: str) -> str | None:
    """Extract a normalized hostname from an HTTP(S) URL or host[:port].

    Reject credentials, invalid ports, missing hosts, and unsupported schemes.
    """
    if not isinstance(target, str):
        return None

    raw = target.strip()
    if not raw:
        return None

    candidate = raw if "://" in raw else f"//{raw}"
    try:
        parsed = urlsplit(candidate)
        if parsed.scheme and parsed.scheme.lower() not in {"http", "https"}:
            return None
        if parsed.username is not None or parsed.password is not None:
            return None
        _ = parsed.port  # validates syntax and port range
        host = parsed.hostname
    except ValueError:
        return None

    return host.rstrip(".").lower() if host else None


def _configured_allowed_hosts() -> frozenset[str]:
    candidates = list(getattr(config, "ALLOWED_TARGETS", []) or [])
    candidates.extend(
        [
            getattr(config, "LAB_TARGET_DOMAIN", ""),
            getattr(config, "LAB_TARGET_IP", ""),
            getattr(config, "WEBGOAT_IP", ""),
            getattr(config, "DVWA_IP", ""),
            getattr(config, "LAB_TARGET_URL", ""),
            getattr(config, "WEBGOAT_URL", ""),
            getattr(config, "DVWA_URL", ""),
            "localhost",
            "127.0.0.1",
        ]
    )
    return frozenset(host for item in candidates if (host := _target_host(item)))


ALLOWED_HOSTS = _configured_allowed_hosts()


def is_authorized_target(target: str) -> bool:
    """Return True only when target's parsed hostname exactly matches allowlist."""
    host = _target_host(target)
    return host is not None and host in ALLOWED_HOSTS


def enforce_target_scope(target: str) -> None:
    """Raise ValueError unless the target hostname is explicitly allowlisted."""
    host = _target_host(target)
    if host is None or host not in ALLOWED_HOSTS:
        raise ValueError(
            f"SCOPE VIOLATION: '{target}' is outside the authorized lab scope. "
            f"Authorized hosts: {', '.join(sorted(ALLOWED_HOSTS))}"
        )

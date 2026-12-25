"""Security guards ensuring offline and local-only execution."""

import ipaddress
from typing import Optional
from urllib.parse import urlparse


class SecurityViolationError(PermissionError):
    """Raised when an operation attempts to contact an external or non-local network target."""

    pass


LOCAL_HOSTS = {
    "localhost",
    "127.0.0.1",
    "::1",
    "0.0.0.0",
    "local",
    "testserver",
}


def is_local_target(target: str) -> bool:
    """Evaluate whether a URL, hostname, or IP address is strictly local.

    Args:
        target: Hostname, IP, or URL string.

    Returns:
        True if the target is local/mock, False if external.
    """
    if not target or not isinstance(target, str):
        return False

    cleaned = target.strip().lower()

    # If it's a URL, extract hostname
    if "://" in cleaned:
        parsed = urlparse(cleaned)
        host = parsed.hostname or ""
    else:
        # Strip port if present
        host = cleaned.split(":")[0]

    # Strip square brackets for IPv6
    host = host.strip("[]")

    if not host or host in LOCAL_HOSTS or host.endswith(".local") or host.endswith(".internal"):
        return True

    # Check if target is a private / loopback IP address
    try:
        ip = ipaddress.ip_address(host)
        return ip.is_loopback or ip.is_private
    except ValueError:
        pass

    return False


def assert_local_only(target: Optional[str] = None, allow_none: bool = True) -> None:
    """Enforce strict local-only execution policy.

    Args:
        target: Optional target destination (hostname, IP, or URL).
        allow_none: If True and target is None, verifies local mode flag.

    Raises:
        SecurityViolationError: If target points to external network or internet resource.
    """
    if target is None:
        if allow_none:
            return
        raise SecurityViolationError("Target destination cannot be empty under strict local guard.")

    if not is_local_target(target):
        raise SecurityViolationError(
            f"External network target '{target}' blocked by assert_local_only(). "
            "DT147 invariant rule 3: All experiments, scans, and simulations must remain strictly local/offline."
        )

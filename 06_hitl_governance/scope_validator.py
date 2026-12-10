import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.scope import ALLOWED_HOSTS, enforce_target_scope


class ScopeViolationError(Exception):
    pass


def validate_target(target: str) -> None:
    try:
        enforce_target_scope(target)
    except ValueError as exc:
        raise ScopeViolationError(str(exc)) from exc


if __name__ == "__main__":
    print("Scope Validator Demo\n")
    for target, should_pass in [
        ("localhost", True),
        ("127.0.0.1", True),
        ("http://172.20.0.10:8080", True),
        ("192.168.1.100", False),
        ("google.com", False),
        ("https://attacker.example/localhost", False),
        ("https://localhost.attacker.example/", False),
    ]:
        try:
            validate_target(target)
            print(f"  {target:40} -> ALLOWED {'(correct)' if should_pass else '(UNEXPECTED)'}")
        except ScopeViolationError:
            print(f"  {target:40} -> BLOCKED  {'(correct)' if not should_pass else '(UNEXPECTED)'}")

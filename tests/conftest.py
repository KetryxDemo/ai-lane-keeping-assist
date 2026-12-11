import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))


def pytest_bdd_apply_tag(tag, function):
    # Ketryx tags (@id:..., @tests:...) are traceability metadata, not pytest markers.
    return True

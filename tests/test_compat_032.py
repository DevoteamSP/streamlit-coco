"""Code written for 0.3.2 keeps working: nothing it could call, import or pass has gone.

``tests/fixtures/api_0.3.2.json`` describes the 0.3.2 release, taken from the source tree of the
cut, with ``snowflake-cortex-agent-sdk`` installed. It holds what 0.3.2 added to the 0.3.1
API: ``Features.diagrams``. The rules are those of ``test_compat_019.py``.
"""

from __future__ import annotations

import json
from pathlib import Path

from api_snapshot import compat_errors

SNAPSHOT = Path(__file__).parent / "fixtures" / "api_0.3.2.json"


def _snapshot() -> dict:
    return json.loads(SNAPSHOT.read_text(encoding="utf-8"))


def test_the_0_3_2_api_is_still_accepted() -> None:
    errors = compat_errors(_snapshot())
    assert not errors, "\n".join(errors)


def test_the_snapshot_holds_what_0_3_2_added() -> None:
    features = _snapshot()["top"]["Features"]
    assert "diagrams" in features["fields"]
    params = {row[0]: row for row in features["init"]}
    assert params["diagrams"][2] == "True"

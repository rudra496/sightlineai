"""Regression tests for SightlineAI middleware hardening and frontend XSS guards."""

from __future__ import annotations

import ast
import re
import time
from collections import defaultdict
from pathlib import Path
from uuid import uuid4

ROOT = Path(__file__).resolve().parent.parent
MAIN_PY = ROOT / "app" / "main.py"
APP_JS = ROOT / "frontend" / "app.js"


def _load_rate_and_request_helpers() -> dict:
    src = MAIN_PY.read_text(encoding="utf-8")
    start = src.index("# Rate limiter (bounded")
    end = src.index('@app.middleware("http")')
    ns = {"time": time, "uuid4": uuid4, "defaultdict": defaultdict}
    exec(compile(src[start:end], str(MAIN_PY), "exec"), ns)
    return ns


def test_main_py_valid_syntax() -> None:
    src = MAIN_PY.read_text(encoding="utf-8")
    ast.parse(src, filename=str(MAIN_PY))
    assert "invalid_content_length" in src
    assert "_safe_request_id(" in src
    assert "_sweep_rate_store(" in src


def test_safe_request_id_accepts_valid_and_rejects_injection() -> None:
    ns = _load_rate_and_request_helpers()
    fn = ns["_safe_request_id"]
    assert fn("req-123_abc.42") == "req-123_abc.42"
    bad_crlf = "abc\r\nX-Evil: 1"
    assert fn(bad_crlf) != bad_crlf
    assert "\r" not in fn(bad_crlf) and "\n" not in fn(bad_crlf)
    assert fn("x" * 128) != "x" * 128
    assert re.fullmatch(r"[0-9a-f-]{36}", fn(None))


def test_rate_limiter_enforces_limit_and_bounds_buckets() -> None:
    ns = _load_rate_and_request_helpers()
    check = ns["_rate_check"]
    store = ns["_rate_store"]
    limit = ns["RATE_LIMIT"]
    max_buckets = ns["MAX_RATE_BUCKETS"]

    store.clear()
    for _ in range(limit):
        assert check("203.0.113.10") is True
    assert check("203.0.113.10") is False

    store.clear()
    for i in range(max_buckets + 50):
        check(f"10.1.{i // 256}.{i % 256}")
    assert len(store) <= max_buckets


def test_rate_limiter_purges_expired_entries() -> None:
    ns = _load_rate_and_request_helpers()
    store = ns["_rate_store"]
    window = ns["RATE_WINDOW"]
    store.clear()
    old_ts = time.time() - window - 10
    store["198.51.100.1"] = [old_ts]
    ns["_last_rate_sweep"] = 0.0
    ns["_sweep_rate_store"](time.time())
    assert "198.51.100.1" not in store


def test_frontend_app_js_escapes_untrusted_sinks() -> None:
    js = APP_JS.read_text(encoding="utf-8")
    assert "function escapeHtml(" in js
    assert "function clampRiskScore(" in js
    assert "escapeHtml(title)" in js
    assert "escapeHtml(value ||" in js
    assert "escapeHtml(data.image_summary)" in js
    assert "escapeHtml(c)" in js
    assert "escapeHtml(r)" in js
    assert "escapeHtml(item.scene)" in js
    assert "clampRiskScore(data.risk_score" in js

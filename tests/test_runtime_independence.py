"""P-EXP-012 Runtime AI Independence: dependency audit + credential-free, AI-blocked W-01 lifecycle."""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
AI_ENV_KEYS = (
    "OPENAI_API_KEY",
    "ANTHROPIC_API_KEY",
    "GEMINI_API_KEY",
    "GOOGLE_API_KEY",
    "AZURE_OPENAI_API_KEY",
    "COHERE_API_KEY",
    "MISTRAL_API_KEY",
)


def test_runtime_source_and_manifests_have_no_mandatory_ai_dependencies() -> None:
    forbidden_patterns = (
        re.compile(r"\bimport\s+(openai|anthropic|langchain|litellm)\b"),
        re.compile(r"\bfrom\s+(openai|anthropic|langchain|litellm|google\.generativeai|google\.genai)\b"),
        re.compile(r"api\.openai\.com|api\.anthropic\.com|generativelanguage\.googleapis\.com"),
    )
    runtime_dirs = [REPO_ROOT / "manorax", REPO_ROOT / "fixture", REPO_ROOT / "extension"]
    for directory in runtime_dirs:
        for file_path in directory.rglob("*"):
            if file_path.is_file() and file_path.suffix in {".py", ".js", ".html"}:
                content = file_path.read_text(encoding="utf-8")
                for pattern in forbidden_patterns:
                    assert not pattern.search(content), f"Found AI reference {pattern.pattern} in {file_path}"

    req_text = (REPO_ROOT / "requirements.txt").read_text(encoding="utf-8").lower()
    for pkg in ("openai", "anthropic", "langchain", "litellm", "google-genai", "google-generativeai"):
        assert pkg not in req_text


def test_complete_deterministic_w01_lifecycle_without_ai_credentials_or_egress(tmp_path: Path) -> None:
    script_path = tmp_path / "run_p_exp_012.py"
    script_path.write_text(
        '''import json
import os
import socket
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

import uvicorn
from playwright.sync_api import sync_playwright

# 1. Verify AI env credentials are absent (boolean only)
AI_KEYS = (
    "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "GEMINI_API_KEY",
    "GOOGLE_API_KEY", "AZURE_OPENAI_API_KEY", "COHERE_API_KEY", "MISTRAL_API_KEY",
)
assert all(k not in os.environ for k in AI_KEYS), "AI credential unexpectedly present"

# 2. Process-local outbound socket guard (allow loopback only)
blocked_sockets: list[tuple[str, int]] = []
_orig_create_conn = socket.create_connection

def _guarded_create_connection(address, *args, **kwargs):
    host, port = address[0], address[1]
    if host not in {"127.0.0.1", "localhost", "::1"}:
        blocked_sockets.append((str(host), int(port)))
        raise PermissionError(f"Blocked external connection to {host}:{port}")
    return _orig_create_conn(address, *args, **kwargs)

socket.create_connection = _guarded_create_connection

# Negative control: external AI endpoint is blocked
neg_blocked = False
try:
    socket.create_connection(("api.openai.com", 443), timeout=1.0)
except PermissionError:
    neg_blocked = True
assert neg_blocked is True
assert ("api.openai.com", 443) in blocked_sockets
blocked_sockets.clear()

from fixture.app import create_app
from manorax.database import create_sqlite_engine, init_database
from manorax.execution_schemas import RuntimePolicy
from manorax.executor import execute_workflow
from manorax.generator import compute_workflow_hash, generate_workflow
from manorax.repair import discover_v2_candidates, evaluate_and_propose_repair
from manorax.revision_service import promote_verified_candidate, rollback_active_revision
from manorax.store import ManoraxStore
from manorax.verifier import verify_run_outcome

work_dir = Path(os.environ["MANORAX_P12_TMP"])
app = create_app(default_variant="v1", force_variant=None)
server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=8765, log_level="warning"))
t = threading.Thread(target=server.run, daemon=True)
t.start()
for _ in range(100):
    try:
        with urllib.request.urlopen("http://127.0.0.1:8765/health", timeout=0.5) as r:
            if r.status == 200:
                break
    except Exception:
        time.sleep(0.05)

try:
    # Step 2-4: Real MV3 extension record -> export
    ext_dir = Path(os.environ["MANORAX_REPO_ROOT"]) / "extension"
    prof_dir = work_dir / "chrome-prof"
    prof_dir.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        ctx = pw.chromium.launch_persistent_context(
            str(prof_dir),
            channel="chromium",
            headless=True,
            accept_downloads=True,
            args=[f"--disable-extensions-except={ext_dir}", f"--load-extension={ext_dir}"],
        )
        try:
            sw = ctx.service_workers[0] if ctx.service_workers else ctx.wait_for_event("serviceworker", timeout=10000)
            ext_id = sw.url.split("/")[2]
            rp = ctx.new_page()
            rp.goto("http://127.0.0.1:8765/reports?variant=v1", wait_until="networkidle")
            rp.select_option("#report-period", "2026-12")
            rp.select_option("#report-type", "inventory")
            pp = ctx.new_page()
            pp.goto(f"chrome-extension://{ext_id}/popup/popup.html", wait_until="domcontentloaded")
            pp.wait_for_timeout(150)
            pp.evaluate("""async () => {
                const tabs = await chrome.tabs.query({ url: "http://127.0.0.1:8765/reports*" });
                await chrome.tabs.update(tabs[0].id, { active: true });
            }""")
            pp.click("#start-btn")
            pp.wait_for_function("() => document.getElementById('status-badge').textContent === 'recording'")
            rp.select_option("#report-period", "2026-11")
            rp.select_option("#report-type", "sales")
            with rp.expect_download():
                rp.click("#export-csv")
            pp.wait_for_function("() => document.getElementById('event-count').textContent === '4'")
            pp.click("#stop-btn")
            pp.wait_for_function("() => document.getElementById('status-badge').textContent === 'stopped'")
            with pp.expect_download() as jdl:
                pp.click("#export-btn")
            rec_path = work_dir / jdl.value.suggested_filename
            jdl.value.save_as(str(rec_path))
        finally:
            ctx.close()

    rec_json = json.loads(rec_path.read_text(encoding="utf-8"))
    wf = generate_workflow(rec_json, input_classification="recorder_export")
    orig_hash = compute_workflow_hash(wf)
    pol = RuntimePolicy()

    db_path = work_dir / "p12.db"
    engine = create_sqlite_engine(db_path)
    init_database(engine)
    store = ManoraxStore(engine)
    store.save_initial_workflow(wf)

    # Step 8-11: V1 -> VERIFIED
    r1 = execute_workflow(wf, pol, work_dir / "v1", run_id="p12-v1", run_registry=store.run_registry)
    assert r1.status == "ACTIONS_COMPLETED"
    v1 = verify_run_outcome(r1, workflow=wf, policy=pol, run_dir=work_dir / "v1", run_registry=store.run_registry)
    assert v1.status == "VERIFIED"
    store.save_verification_result(v1)

    # Step 12-27: V2 fail -> discover -> propose -> approve -> consume -> execute -> verify -> promote
    app.state.force_variant = "v2"
    rf = execute_workflow(wf, pol, work_dir / "v2-fail", run_id="p12-fail", run_registry=store.run_registry)
    assert rf.failure_code == "LOCATOR_NOT_FOUND"
    obs = discover_v2_candidates(pol)
    ev = evaluate_and_propose_repair(rf, wf, pol, obs)
    assert ev.outcome == "PROPOSAL_CREATED" and ev.proposal is not None and ev.candidate_revision is not None
    cand = ev.candidate_revision.workflow
    store.save_candidate_revision(cand, parent_revision_id="w01-report-download:v1", proposal=ev.proposal)
    store.save_repair_proposal(ev.proposal, original_revision_id="w01-report-download:v1", candidate_revision_id="w01-report-download:v2")
    appr = store.approval_store.issue_decision(ev.proposal, "APPROVE", original_workflow=wf, policy=pol)
    rr = execute_workflow(
        cand, pol, work_dir / "v2-rep", run_id="p12-rep",
        repair_approval=appr, approval_store=store.approval_store,
        repair_proposal=ev.proposal, original_workflow=wf, run_registry=store.run_registry,
    )
    assert rr.status == "ACTIONS_COMPLETED"
    vr = verify_run_outcome(
        rr, workflow=cand, policy=pol, run_dir=work_dir / "v2-rep",
        run_registry=store.run_registry, repair_proposal=ev.proposal, repair_approval=appr,
    )
    assert vr.status == "VERIFIED" and vr.promotion_eligible is True
    store.save_verification_result(vr)
    promote_verified_candidate(
        store, workflow_id=wf.workflow_id, candidate_revision_id="w01-report-download:v2",
        verification_id=vr.verification_id, policy=pol, expected_active_revision_id="w01-report-download:v1",
    )
    assert compute_workflow_hash(store.get_workflow_revision("w01-report-download:v1")) == orig_hash
    engine.dispose()

    # Step 28-32: Restart -> reuse blocked -> rollback -> audit
    engine2 = create_sqlite_engine(db_path)
    init_database(engine2)
    store2 = ManoraxStore(engine2)
    reuse = execute_workflow(
        cand, pol, work_dir / "reuse", run_id="p12-reuse",
        repair_approval=appr, approval_store=store2.approval_store,
        repair_proposal=ev.proposal, original_workflow=wf, run_registry=store2.run_registry,
    )
    assert reuse.status == "BLOCKED" and reuse.failure_code == "APPROVAL_REUSED"
    rollback_active_revision(
        store2,
        workflow_id=wf.workflow_id,
        target_revision_id="w01-report-download:v1",
        expected_active_revision_id="w01-report-download:v2",
        authorized_by="owner",
    )
    assert len(store2.list_audit_events(wf.workflow_id)) >= 6

    # Negative wrong-output under same credential-free + AI-blocked conditions
    app.state.force_variant = "wrong-output"
    rw = execute_workflow(wf, pol, work_dir / "wrong", run_id="p12-wrong", run_registry=store2.run_registry)
    assert rw.status == "ACTIONS_COMPLETED"
    vw = verify_run_outcome(rw, workflow=wf, policy=pol, run_dir=work_dir / "wrong", run_registry=store2.run_registry)
    assert vw.status == "NOT_VERIFIED"
    store2.save_verification_result(vw)
    assert store2.get_active_revision(wf.workflow_id).revision_id == "w01-report-download:v1"
    engine2.dispose()

    assert blocked_sockets == []
    print("P_EXP_012_LIFECYCLE_OK")
finally:
    server.should_exit = True
    t.join(timeout=3.0)
''',
        encoding="utf-8",
    )

    clean_env = {k: v for k, v in os.environ.items() if k not in AI_ENV_KEYS}
    clean_env["PYTHONPATH"] = str(REPO_ROOT)
    clean_env["MANORAX_REPO_ROOT"] = str(REPO_ROOT)
    clean_env["MANORAX_P12_TMP"] = str(tmp_path)

    proc = subprocess.run(
        [sys.executable, str(script_path)],
        cwd=str(REPO_ROOT),
        env=clean_env,
        capture_output=True,
        text=True,
        timeout=180,
    )
    assert proc.returncode == 0, f"STDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}"
    assert "P_EXP_012_LIFECYCLE_OK" in proc.stdout

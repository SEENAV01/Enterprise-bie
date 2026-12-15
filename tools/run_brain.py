"""Run BIE brain sections on a real chapter.

  --section understand   Section 1: the chapter PDF → chapter_map.json, MAP.md
  --section lesson       Section 2: a chapter map (--chapter-map, path or https URL) → lesson_plan.json, SCRIPT.md
  --section director     Section 3: --from-run (folder or URL with chapter_map.json and lesson_plan.json) → director.json
  --section notes        Section 7: --chapter-map → notes.json, NOTES.html (interactive slides; print view = PDF)
  --section game         Section 6 (design): --chapter-map → game_design.json, GAME.md
  --section canvas       Section 3c (Task 046 Part C): --from-run (with lesson_plan.json) → plans/, video_specs/, canvas.json, CANVAS.md;
                         one canvas (B) or world (C) plan per script part, written by the maker and checked by code
  --section visual       Section 4: --from-run (with director.json) → assets/, video_specs/, VISUAL.md, stills/; --render adds MP4 previews
  --section chain        Sections 1, 2, 3, 6 (design) and 7 in one run; --with-visual adds Section 4; --with-canvas adds Section 3c
                         (the canvas director, Task 048 one-button plumbing: the book to video specs in one job; --render renders them)
  --section coder        BIE's coder (Task 046 Part D2 addendum): --from-run (a canvas run with needs.json) [--library <shared
                         library>] → made/, made.json, MADE.md; an SVG for each need no source had, checked by code

  python tools/run_brain.py --section understand --source <pdf path or https URL> --out <dir> \
      --title "10. Tissues and Its Types" --subject "Science and Technology" --learners "UPSC / State PCS aspirants" \
      --exam "UPSC / State PCS" --language Hinglish --maker anthropic --reviewer openai

Keys come only from environment variables (GitHub Actions secrets). The maker and the reviewer must be
different providers; while only one provider key is usable, the same provider is allowed with another
model (--reviewer-model; temporary, marked "same_company_temporary" in every record). Outputs in --out:
chapter_map.json, MAP.md, records/ (one process record per step, images by hash only), LEDGER.jsonl (every
provider call with tokens and estimated cost) and SUMMARY.json (also printed as ::notice annotations).
--fake runs offline with the deterministic brain fake.

Cost guard ("pahra", bie/model_gateway/live/budget.py): before any work, an estimate in rupees per section
("Andaaza Rs X, seema Rs Y") and one tiny preflight call per route; a failed preflight (balance, budget,
key) stops the run before real work. --max-inr (default 300) is a hard cap checked before every call: a
call that would cross it is not sent, passed work is kept and the status is "stopped: budget". SUMMARY.json
reports rupees per section and per page (price-table estimates, not the bill) and keeps real_bill_inr for
the dashboard amount.

Codex maker (Task 044): --maker codex runs the maker through OpenAI's Codex CLI signed in with Navin's
ChatGPT Pro plan (``codex exec``; BIE_CODEX_BIN names the CLI, BIE_CODEX_MODEL the model). It runs only on
Navin's private machine (deployment/codex-vm/), never in this public repository's GitHub Actions. Its calls
cost no rupees; they use the plan, whose usage is shown before and after the run. A used-up plan window
ends the run as "stopped: plan limit"; --resume-from continues it later. --reviewer codex (Navin, 27 October
2026: no waiting on the free Google key, no paid call) runs the checker on the plan too, in a fresh call;
with --maker codex it needs --reviewer-model (another plan model, or "same": the weakest check, marked
same_model_temporary in every record).
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import sys
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from bie.brain import cost as cost_module  # noqa: E402
from bie.brain import formats  # noqa: E402
from bie.brain import level as level_module  # noqa: E402
from bie.brain import rulebook as rulebook_module  # noqa: E402
from bie.brain.fake import BrainFakeClient  # noqa: E402
from bie.brain.pages import load_pages, parse_page_range  # noqa: E402
from bie.brain.runner import SectionRunner  # noqa: E402
from bie.brain.canvas_director import run_canvas  # noqa: E402
from bie.brain.director import run_director  # noqa: E402
from bie.brain.game import run_game_design  # noqa: E402
from bie.brain.lesson import run_lesson  # noqa: E402
from bie.brain.prerequisites import run_trim  # noqa: E402
from bie.brain.notes import run_notes  # noqa: E402
from bie.brain.understanding import Course, run_chapter  # noqa: E402
from bie.brain.visual import run_visual  # noqa: E402
from bie.model_gateway.gpt_adapter import GPTAdapter  # noqa: E402
from bie.model_gateway.live.budget import COST_NOTE, CostGuard, preflight, preflight_message, usd_inr  # noqa: E402
from bie.model_gateway.live.codex_client import DEFAULT_MODEL as CODEX_MODEL, CodexExecClient  # noqa: E402
from bie.model_gateway.live.pricing import SUBSCRIPTION_VIAS  # noqa: E402
from bie.model_gateway.live.config import (ADAPTERS, MODEL_ENV, PROVIDERS, VIA_ENV, all_keys, build_routes,  # noqa: E402
                                           make_client, route_for)
from bie.model_gateway.live.errors import redact  # noqa: E402
from bie.model_gateway.live.gateway import LiveGateway  # noqa: E402
from bie.model_gateway.live.ledger import UsageLedger  # noqa: E402
from run_blind_test import apply_overrides, notice, read_source  # noqa: E402


def read_text(source: str) -> str:
    if source.startswith("https://"):
        import urllib.request
        with urllib.request.urlopen(urllib.request.Request(source, headers={"user-agent": "bie-brain/1"}), timeout=120) as response:
            return response.read(50 * 1024 * 1024).decode("utf-8")
    path = (ROOT / source).resolve() if not Path(source).is_absolute() else Path(source)
    return path.read_text(encoding="utf-8")


# Output cap of a review call (seekh, 25 October 2026, from job B2: v5's review ran away to the 32,000-token cap, billed about
# Rs 44, and failed anyway). Measured on every review call on blindtest-results (141 calls, 99 answered, 21-24 October
# 2026): the largest Task 045d script review answered 1,612 output tokens, the largest review of any kind 3,744 (its
# reasoning included, a GPT chapter-map review); none came near 12,000. Gemini through Google counts its thinking inside
# the same cap (smoke run 40114580580: 208 of 217 output tokens were thinking), so the cap leaves room for that: 12,000
# is about 3 times the largest review and stops a runaway at three-eighths of the old output.
REVIEW_OUTPUT_TOKENS = 12000


def build_gateway(maker, reviewer, *, fake, ledger, max_output_tokens, reviewer_model="", guard=None,
                  review_output_tokens=REVIEW_OUTPUT_TOKENS):
    """(gateway, reviewer route). A same-provider reviewer gets its own route ``<provider>-checker`` with
    ``reviewer_model``, which must differ from the maker's model; ``reviewer_model="same"`` is the one explicit
    exception (the key allows a single model: the maker's model checks in a fresh call, marked
    same_model_temporary, kamzor jaanch). The ``codex`` maker always runs the Codex CLI named by BIE_CODEX_BIN
    (``--fake`` replaces only the API routes, so tests use a fake executable). The reviewer's route is its own
    client with the smaller ``review_output_tokens`` cap; the maker keeps ``max_output_tokens``."""
    same = maker == reviewer
    if same and not reviewer_model:
        raise SystemExit("MAKER_AND_REVIEWER_MUST_DIFFER: a same-company checker needs --reviewer-model")
    makers = [maker] if maker and maker != "codex" else []
    checkers = [reviewer] if reviewer and not same and reviewer != "codex" else []
    codex_model = os.environ.get("BIE_CODEX_MODEL") or CODEX_MODEL
    if fake:
        routes = {p: ADAPTERS[p](BrainFakeClient(p), f"fake-{p}") for p in makers + checkers}
    else:
        routes, missing = build_routes(makers, max_output_tokens=max_output_tokens, stream=True)
        checking, missing_checker = build_routes(checkers, max_output_tokens=review_output_tokens, stream=True)
        routes.update(checking)
        missing += missing_checker
        if missing:
            raise SystemExit("NOT_CONFIGURED:" + ",".join(missing))
    if maker == "codex":
        routes["codex"] = GPTAdapter(CodexExecClient(), codex_model)
    route = reviewer
    if reviewer == "codex" and not same:
        # Navin, 27 October 2026: the checker on the ChatGPT plan too (Rs 0) when the free key is used up and no paid
        # call is wanted; its own CodexExecClient, so the review is a fresh call.
        routes["codex"] = GPTAdapter(CodexExecClient(), reviewer_model if reviewer_model and reviewer_model != "same" else codex_model)
    if reviewer and reviewer_model:
        same_model = reviewer_model == "same"
        if same_model and not same:
            raise SystemExit("SAME_MODEL_CHECKER_NEEDS_THE_SAME_PROVIDER")
        route = f"{reviewer}-checker" if same else reviewer
        if reviewer == "codex":
            client = CodexExecClient()
            model = routes[maker].model if same_model else reviewer_model
        elif fake:
            client = BrainFakeClient(reviewer)
            model = routes[maker].model if same_model else "fake-" + reviewer_model.replace("/", "-")
        else:
            via, key = route_for(reviewer)
            client = make_client(reviewer, key, via=via, max_output_tokens=review_output_tokens, stream=True)
            model = routes[maker].model if same_model else reviewer_model
        if same and model == routes[maker].model and not same_model:
            raise SystemExit("MAKER_AND_REVIEWER_MUST_DIFFER: the checker needs another model than the maker "
                             "(or --reviewer-model same, the weakest check)")
        routes[route] = (GPTAdapter if reviewer == "codex" else ADAPTERS[reviewer])(client, model)
    extra = {"sleep": lambda s: None} if fake else {}
    return LiveGateway(routes, ledger=ledger, guard=guard, **extra), route


def page_total(pdf_bytes: bytes, spec: str | None) -> int:
    import pypdfium2 as pdfium

    from bie.brain.pages import parse_page_range
    document = pdfium.PdfDocument(pdf_bytes)
    try:
        count = len(document)
    finally:
        document.close()
    return len(parse_page_range(spec, count))


GRACEFUL = ("stopped", "stopped: budget", "stopped: plan limit", "stopped: level")


def book_text(*, pdf: bytes | None = None, pages: str | None = None, chapter: dict | None = None) -> str:
    """The book's own text for the level inference: the selected pages' blocks, or a chapter map's item content."""
    if pdf is not None:
        _, _, page_list = load_pages(pdf, pages, with_images=False)
        return "\n".join(block.text for page in page_list for block in page.blocks)
    items = (chapter or {}).get("items") or {}
    return "\n".join(str(item.get("content") or "") for item in items.values())


def chapter_pages(chapter: dict) -> int:
    return len(chapter.get("pages") or []) or int(chapter.get("page_count") or 1)


def stop_status(guard) -> str:
    reason = guard.stop_reason or ""
    if reason.startswith("plan_limit"):
        return "stopped: plan limit"
    return "stopped: balance" if reason.startswith("balance") else "stopped: budget"


def plan_usage(gateway) -> dict:
    """The plan usage of every subscription route (Codex), numbers only."""
    return {route: adapter.client.plan_usage() for route, adapter in gateway.routes.items()
            if callable(getattr(getattr(adapter, "client", None), "plan_usage", None))}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--section", choices=("understand", "lesson", "director", "notes", "game", "visual", "canvas", "chain", "coder", "showplan", "notespages", "gamelevels"),
                        default="understand")
    parser.add_argument("--source", help="chapter PDF (understand, chain)")
    parser.add_argument("--chapter-map", help="chapter_map.json from an earlier run (lesson; director, visual and canvas when --from-run has none)")
    parser.add_argument("--library", default="", help="canvas, coder: BIE's shared asset library (a folder or an https URL with index.json; "
                                                     "Task 046 Part D1: the images the fetch step found for earlier needs)")
    parser.add_argument("--from-run", help="folder or https URL of an earlier run with chapter_map.json and lesson_plan.json (director)")
    parser.add_argument("--resume-from", help="folder or https URL of an earlier run: understand/chain reuse its passed pages, "
                                              "lesson reuses its passed plan and scripts (when they pass today's checks), canvas "
                                              "continues from every part's answers (checked again by today's code; a part that "
                                              "passes costs no maker call)")
    parser.add_argument("--videos", default="", help="visual: only these video ids, for example v1,v2; lesson with --resume-from: only these scripts are worked on, the rest are kept as they were")
    parser.add_argument("--render", action="store_true", help="visual, canvas: also render a silent MP4 preview of every video")
    parser.add_argument("--with-visual", action="store_true", help="chain: also run Section 4")
    parser.add_argument("--with-show", action="store_true", help="chain: also run the Phase 1 slots on what passed - scene plans "
                        "(showplan), notes pages and game levels (agreement of 3 November 2026, part E)")
    parser.add_argument("--with-canvas", action="store_true", help="chain: also run Section 3c, the canvas director, on the passed "
                                                                  "scripts (--videos: only these; --library: BIE's shared library)")
    parser.add_argument("--pages")
    parser.add_argument("--out", required=True)
    parser.add_argument("--title", default="")
    parser.add_argument("--subject", default="")
    parser.add_argument("--learners", default="")
    parser.add_argument("--exam", default="")
    parser.add_argument("--language", default="Hinglish")
    parser.add_argument("--level", default="", help="level profile id (bie/brain/rulebook/level_profiles.json: school, neet_11_12, "
                        "upsc_pcs, revision); default: from the course words and the book's text")
    parser.add_argument("--length-rule", default="", choices=["", "pages", "content"],
                        help="narration length: pages = S2-01, 6-8 minutes per book page (the default); content = S2-11, minutes "
                        "from the items' depth (Navin, 5 November 2026, for a dense book)")
    parser.add_argument("--trust-level", action="store_true",
                        help="Navin's answer: teach at the setting's level even where the book reads as another band")
    parser.add_argument("--maker", choices=PROVIDERS + ("codex",), default="openai",
                        help="codex = GPT through the ChatGPT Pro plan with the Codex CLI (private machine only)")
    parser.add_argument("--reviewer", choices=PROVIDERS + ("codex",), default="google",
                        help="codex = the checker on the ChatGPT plan through the Codex CLI too (Navin, 27 October 2026; with "
                             "--maker codex it needs --reviewer-model: another model, or 'same' for the maker's model in a fresh "
                             "call, kamzor jaanch)")
    parser.add_argument("--reviewer-model", default="", help="checker model; required when maker and reviewer are the same "
                                                             "provider (temporary same-company checker); 'same' = the maker's "
                                                             "model in a fresh call when the key allows only one model "
                                                             "(kamzor jaanch, marked same_model_temporary)")
    parser.add_argument("--max-inr", type=float, default=300.0, help="hard cost cap in rupees for this run (default 300)")
    parser.add_argument("--models", default="", help="for example anthropic=anthropic/claude-opus-5.5")
    parser.add_argument("--routes", default="", help="for example anthropic=aicredits")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--max-rounds", type=int, default=3)
    parser.add_argument("--max-output-tokens", type=int, default=32000, help="output cap of the maker's calls")
    parser.add_argument("--review-output-tokens", type=int, default=REVIEW_OUTPUT_TOKENS,
                        help=f"output cap of the reviewer's calls (default {REVIEW_OUTPUT_TOKENS}, measured from earlier reviews)")
    parser.add_argument("--course", default="", help="title=...;subject=...;learners=...;exam=...;language=... (overrides)")
    parser.add_argument("--fake", action="store_true")
    args = parser.parse_args(argv)
    for pair in filter(None, (part.strip() for part in args.course.split(";"))):
        key, sep, value = pair.partition("=")
        if not sep or key.strip() not in ("title", "subject", "learners", "exam", "language", "level"):
            raise SystemExit("BAD_COURSE_FIELD:" + pair)
        setattr(args, key.strip(), value.strip())
    if args.level and args.level not in level_module.load().profiles:
        raise SystemExit("UNKNOWN_LEVEL:" + args.level + " (known: " + ", ".join(level_module.load().profiles) + ")")
    if args.maker == args.reviewer and not args.reviewer_model:
        raise SystemExit("MAKER_AND_REVIEWER_MUST_DIFFER")
    if args.max_inr <= 0:
        raise SystemExit("MAX_INR_MUST_BE_POSITIVE")
    if args.review_output_tokens < 1000 or args.max_output_tokens < 1000:
        raise SystemExit("OUTPUT_TOKENS_TOO_SMALL: --max-output-tokens and --review-output-tokens need at least 1000")
    apply_overrides(args.models, MODEL_ENV, "MODEL")
    apply_overrides(args.routes, VIA_ENV, "ROUTE")
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    secrets = all_keys()
    ledger = UsageLedger(out / "LEDGER.jsonl")
    summary = {"section": args.section, "fake": args.fake, "maker": args.maker, "reviewer": args.reviewer}
    rate = usd_inr()
    guard = CostGuard(args.max_inr, rate=rate)
    pages, previous_lesson = 0, None
    try:
        gateway, reviewer = build_gateway(args.maker, args.reviewer, fake=args.fake, ledger=ledger,
                                          max_output_tokens=args.max_output_tokens, reviewer_model=args.reviewer_model,
                                          guard=guard, review_output_tokens=args.review_output_tokens)
        summary["models"] = {route: gateway.model_of(route) for route in gateway.routes}
        book = rulebook_module.load()
        runner = SectionRunner(gateway, maker=args.maker, reviewer=reviewer, rulebook=book, records_dir=out / "records")
        summary.update(reviewer_route=reviewer, reviewer_independence=runner.independence)
        course = Course(title=args.title or "Chapter", subject=args.subject or "as in the chapter",
                        learners=args.learners or "learners of this book", exam=args.exam or "their exam", language=args.language,
                        level=args.level, length_rule=args.length_rule or "pages")
        summary.update(status="ok", rulebook=book.version)
        # Inputs first, so the estimate knows the page count.
        if args.section in ("understand", "chain"):
            if not args.source:
                raise SystemExit("SOURCE_REQUIRED")
            pdf = read_source(args.source)
            pages = page_total(pdf, args.pages)
            text = book_text(pdf=pdf, pages=args.pages)
            previous = formats.accept("chapter_map", json.loads(read_text(args.resume_from.rstrip("/") + "/chapter_map.json")),
                                      where="chapter_map.json (resume_from)") if args.resume_from else None
            if previous and previous.get("source_sha256") == hashlib.sha256(pdf).hexdigest():
                selected = set(parse_page_range(args.pages, previous.get("page_count") or pages))
                reused = sum(1 for p in previous.get("pages") or [] if p.get("status") == "passed" and p["page"] in selected)
                summary["resume"] = {"pages_reused": reused, "pages_to_run": pages - reused}
        elif args.section == "coder":
            if not args.from_run:
                raise SystemExit("FROM_RUN_REQUIRED")
            base = args.from_run.rstrip("/") + "/"
            needs = formats.accept("needs", json.loads(read_text(base + "needs.json")), where=base + "needs.json")
            try:
                coder_course = json.loads(read_text(base + "canvas.json")).get("course") or {}
            except Exception:                                    # a needs file alone is enough; the course only words the spec
                coder_course = {}
            text = ""
        elif args.section in ("lesson", "notes", "game", "notespages", "gamelevels"):
            if not args.chapter_map:
                raise SystemExit("CHAPTER_MAP_REQUIRED")
            chapter = formats.accept("chapter_map", json.loads(read_text(args.chapter_map)), where=args.chapter_map)
            if args.length_rule:                     # the lesson's budgets read the rule from the map's course
                chapter["course"] = dict(chapter["course"], length_rule=args.length_rule)
            if args.section == "lesson" and args.resume_from:
                previous_lesson = formats.accept("lesson_plan", json.loads(read_text(args.resume_from.rstrip("/") + "/lesson_plan.json")),
                                                 where="lesson_plan.json (resume_from)")
            course = Course(**chapter["course"]) if not args.course else course
            pages = chapter_pages(chapter)
            text = book_text(chapter=chapter)
        else:
            if not args.from_run:
                raise SystemExit("FROM_RUN_REQUIRED")
            base = args.from_run.rstrip("/") + "/"
            # a lesson run folder holds no chapter_map.json (the lesson read its map from a URL): --chapter-map names it then
            chapter = formats.accept("chapter_map", json.loads(read_text(args.chapter_map if args.chapter_map else base + "chapter_map.json")),
                                     where="chapter_map.json")
            lesson = formats.accept("lesson_plan", json.loads(read_text(base + "lesson_plan.json")), where=base + "lesson_plan.json")
            if args.section == "visual":
                director = json.loads(read_text(base + "director.json"))
            course = Course(**chapter["course"]) if not args.course else course
            pages = chapter_pages(chapter)
            text = book_text(chapter=chapter)
        # The level (Task 045d): the setting's profile, checked against the book's text; a disagreement is Navin's to settle.
        if args.level:
            course = replace(course, level=args.level)
        chosen = level_module.choose(course, text, trust_setting=args.trust_level or args.section == "coder")
        course = replace(course, level=chosen.profile_id)
        summary["level"] = chosen.as_dict()
        notice("level", f"{chosen.profile_id} ({chosen.source}; book band: {chosen.band or 'unknown'}; {chosen.evidence.get('reason', '')})")
        if chosen.disagreement:
            summary.update(status="stopped: level", error=chosen.disagreement)
            notice("level disagreement", chosen.disagreement, "warning")
        maker_via = getattr(getattr(gateway.routes[args.maker], "client", None), "via", "direct")
        reviewer_via = getattr(getattr(gateway.routes[reviewer], "client", None), "via", "direct") if reviewer in gateway.routes else "direct"
        estimate = cost_module.estimate(args.section, summary.get("resume", {}).get("pages_to_run", pages), rate=rate,
                                        maker_model=gateway.model_of(args.maker), reviewer_model=gateway.model_of(reviewer),
                                        with_visual=args.with_visual, with_canvas=args.with_canvas and args.section == "chain",
                                        with_show=args.with_show and args.section == "chain",
                                        maker_subscription=maker_via in SUBSCRIPTION_VIAS,
                                        reviewer_subscription=reviewer_via in SUBSCRIPTION_VIAS)
        summary["estimate"] = estimate
        notice("pahra andaaza", cost_module.estimate_line(estimate, args.max_inr),
               "warning" if estimate["total_inr"] > args.max_inr else "notice")
        # the canvas section has no reviewer round (layout is checked by code), so only the maker's route is checked: a job
        # without a reviewer route must not stop on the VM's default reviewer (28 October 2026: gemini-3.1-pro not found)
        routes = [args.maker] if args.section in ("canvas", "coder", "showplan", "notespages", "gamelevels") else None
        checked = (preflight(gateway, routes=routes, vision=args.section in ("understand", "chain", "visual")) if summary["status"] == "ok"
                   else {"passed": False, "routes": {}, "skipped": summary["status"]})   # a level stop spends nothing
        summary["preflight"] = checked
        for route, entry in checked["routes"].items():
            if entry["status"] != "ok":
                notice(f"pahra preflight {route}", redact(preflight_message(route, entry), secrets), "error")
            elif entry.get("wallet"):
                notice(f"pahra wallet {route}", redact(json.dumps(entry["wallet"]), secrets))
            if entry.get("plan_usage_before"):
                notice(f"pahra plan {route}", "before the run: " + redact(json.dumps(entry["plan_usage_before"]), secrets))
        if not checked["passed"] and summary["status"] == "ok":
            summary.update(status="stopped: preflight",
                           error="a preflight call failed, so no section was run (see the pahra preflight annotations)")
        if args.section in ("understand", "chain") and summary["status"] == "ok":
            chapter = run_chapter(pdf, course, runner, out, pages=args.pages, workers=args.workers,
                                  max_rounds=args.max_rounds, previous_chapter=previous, max_output_tokens=args.max_output_tokens)
            summary.update(quality=chapter["quality"], map_status=chapter["map_status"],
                           pages=[{k: p[k] for k in ("page", "status", "rounds", "reused", "cost_usd", "seconds")} for p in chapter["pages"]])
            # a run whose chapter map or pages did not pass says so beside "ok" (GPT-6.3 Astra's review for Navin, 15
            # December 2026: "critical stage failure ko overall success ke andar easily overlook nahi hona chahiye")
            failed = (["chapter map"] if chapter["map_status"] != "passed" else []) + [
                f"page {p['page']}" for p in chapter["pages"] if p.get("status") not in ("passed", "reused")]
            if failed:
                summary["failed_parts"] = failed
            if guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
            elif args.section == "chain" and chapter["map_status"] != "passed":
                summary.update(status="stopped", error="the chapter map did not pass, so the lesson and director were not run")
        if args.section in ("notes", "chain") and summary["status"] == "ok":
            notes = run_notes(chapter, course, runner, out, workers=args.workers, max_rounds=args.max_rounds)
            summary.update(notes_quality=notes["quality"])
        if guard.stopped and summary["status"] == "ok":
            summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if args.section in ("game", "chain") and summary["status"] == "ok":
            game = run_game_design(chapter, course, runner, out, max_rounds=args.max_rounds)
            summary.update(game_quality=game["quality"])
        if guard.stopped and summary["status"] == "ok":
            summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if args.section in ("lesson", "chain") and summary["status"] == "ok":
            chapter, trim = run_trim(chapter, course, runner, out, max_rounds=args.max_rounds)
            summary["prerequisite_trim"] = trim
            if trim["status"] not in ("not needed", "passed"):
                summary.update(status="stopped", error="the map's prerequisites could not be trimmed (S1-12), so no lesson was planned")
            elif guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if args.section in ("lesson", "chain") and summary["status"] == "ok":
            lesson = run_lesson(chapter, course, runner, out, workers=args.workers, max_rounds=args.max_rounds,
                                max_output_tokens=args.max_output_tokens, previous_lesson=previous_lesson,
                                only=[v.strip() for v in args.videos.split(",") if v.strip()] or None)
            if lesson.get("resume_notes") or lesson.get("plan_reused"):
                summary["resume"] = dict(summary.get("resume") or {}, plan_reused=lesson["plan_reused"],
                                         scripts_reused=lesson["quality"]["videos_reused"], notes=lesson["resume_notes"])
            summary.update(lesson_quality=lesson["quality"],
                           videos=[{k: v[k] for k in ("video_id", "status", "rounds", "cost_usd")} for v in lesson["videos"]])
            if guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
            elif args.section == "chain" and not lesson["quality"]["videos_passed"]:
                summary.update(status="stopped", error="no lesson script passed, so the director was not run")
        if args.section in ("director", "chain") and summary["status"] == "ok":
            director = run_director(chapter, lesson, course, runner, out, workers=args.workers, max_rounds=args.max_rounds)
            summary.update(director_quality=director["quality"])
        if guard.stopped and summary["status"] == "ok":
            summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if summary["status"] == "ok" and (args.section == "canvas" or (args.section == "chain" and args.with_canvas)):
            # chain --with-canvas (Task 048, one-button plumbing): the scripts that passed in this run go on to the canvas director
            wanted = [v.strip() for v in args.videos.split(",") if v.strip()]
            if args.section == "chain":
                passed = {v["video_id"] for v in lesson["videos"] if v.get("status") == "passed"}
                wanted = [v for v in (wanted or sorted(passed, key=lambda x: (len(x), x))) if v in passed]
            previous = None
            if args.resume_from and args.section == "canvas":
                from bie.brain.canvas_director import resume_answers
                previous = resume_answers(read_text, args.resume_from)
            planned = run_canvas(chapter, lesson, course, runner, out, videos=wanted or None, workers=args.workers, max_rounds=args.max_rounds,
                                 shared_library=args.library or None, previous=previous)
            summary.update(canvas_quality=planned["quality"])
            if guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if summary["status"] == "ok" and args.section == "chain" and args.with_show:
            # part E: one chain from the book to the new slots (scene plans, notes pages, game levels)
            from bie.brain.show_director import run_show_director
            from bie.brain.show_writers import run_game_levels, run_notes_pages
            planned = run_show_director(lesson, course, runner, out, max_rounds=args.max_rounds)
            summary.update(showplan_quality={"passed": planned["passed"], "first_try": planned["first_try"],
                                             "videos": len(planned["videos"])})
            if not guard.stopped:
                summary.update(notes_pages=run_notes_pages(chapter, course, runner, out, max_rounds=args.max_rounds))
            if not guard.stopped:
                summary.update(game_levels=run_game_levels(chapter, course, runner, out, max_rounds=args.max_rounds))
            if guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if summary["status"] == "ok" and args.section == "notespages":
            from bie.brain.show_writers import run_notes_pages
            summary.update(notes_pages=run_notes_pages(chapter, course, runner, out, max_rounds=args.max_rounds))
            if guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if summary["status"] == "ok" and args.section == "gamelevels":
            from bie.brain.show_writers import run_game_levels
            summary.update(game_levels=run_game_levels(chapter, course, runner, out, max_rounds=args.max_rounds))
            if guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if summary["status"] == "ok" and args.section == "showplan":
            # Phase 1 part C (agreement of 3 November 2026): the director writes scene plans in the plan language;
            # the compiler is the code check, so no reviewer round
            from bie.brain.show_director import run_show_director
            wanted = [v.strip() for v in args.videos.split(",") if v.strip()]
            planned = run_show_director(lesson, course, runner, out, videos=wanted or None, max_rounds=args.max_rounds)
            summary.update(showplan_quality={"passed": planned["passed"], "first_try": planned["first_try"],
                                             "videos": len(planned["videos"])})
            if guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if summary["status"] == "ok" and args.section == "coder":
            from bie.brain.assets import AssetLibrary, seed_library
            from bie.brain.coder import run_coder
            library = None
            if args.library:
                library = AssetLibrary(out / "library_seen")
                summary["library_seeded"] = seed_library(library, args.library)
            made = run_coder(needs, runner, out, course=coder_course, library=library, workers=args.workers, max_rounds=args.max_rounds)
            summary.update(coder_quality=made["quality"])
            if guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if summary["status"] == "ok" and (args.section == "visual" or (args.section == "chain" and args.with_visual)):
            wanted = {v.strip() for v in args.videos.split(",") if v.strip()}
            if wanted:
                director = dict(director, videos=[v for v in director["videos"] if v["video_id"] in wanted])
            visual = run_visual(chapter, lesson, director, course, runner, out, workers=args.workers, max_rounds=args.max_rounds)
            summary.update(visual_quality=visual["quality"])
            if guard.stopped:
                summary.update(status=stop_status(guard), stop_reason=guard.stop_reason)
        if summary["status"] == "ok" and args.section in ("visual", "canvas", "chain") and (args.section != "chain" or args.with_visual
                                                                                              or args.with_canvas):
            if args.render:
                from bie.brain.video.render import RenderError, mp4
                (out / "videos").mkdir(exist_ok=True)
                for spec_path in sorted((out / "video_specs").glob("*.json")):
                    try:
                        mp4(formats.accept("video_spec", json.loads(spec_path.read_text(encoding="utf-8")), where=str(spec_path)),
                            out / "videos" / (spec_path.stem + ".mp4"),
                            dist=out / "_preview", assets=out / "assets")
                    except RenderError as exc:
                        summary.setdefault("render_errors", []).append(f"{spec_path.stem}: {str(exc)[:300]}")
    except SystemExit:
        raise
    except Exception as exc:  # report every failure without leaking a key
        summary.update(status="failed", error=redact(f"{type(exc).__name__}: {exc}", secrets)[:500])
    summary["ledger_calls"] = len(ledger.rows)
    summary["ledger_cost_usd"] = round(sum(r.get("cost_usd") or 0.0 for r in ledger.rows), 6)
    summary["cost"] = dict(cost_module.actual(ledger.rows, pages=summary.get("resume", {}).get("pages_to_run", pages), rate=rate),
                           cap=guard.report(), note=COST_NOTE, real_bill_inr=None)
    if "gateway" in locals():
        after = plan_usage(gateway)
        if after:
            summary["plan_usage_after"] = after
            notice("pahra plan", "after the run: " + redact(json.dumps(after), secrets))
    text = redact(json.dumps(summary, indent=2, sort_keys=True, ensure_ascii=False), secrets)
    (out / "SUMMARY.json").write_text(text + "\n", encoding="utf-8")
    spent = summary["cost"]
    notice("pahra kharch", f"Kharch Rs {spent['total_inr']:g}" + (f" (Rs {spent['inr_per_page']:g} per page, {pages} pages)" if pages else "")
           + f", seema Rs {args.max_inr:g}; " + ", ".join(f"{k} Rs {v['inr']:g}" for k, v in spent["sections"].items())
           + ". Ledger estimate, not the bill.", "warning" if guard.stopped else "notice")
    level = ("notice" if summary["status"] == "ok" and not summary.get("failed_parts")
             else "warning" if summary["status"] in GRACEFUL + ("ok",) else "error")
    notice("bie brain " + args.section, redact(json.dumps({k: summary.get(k) for k in
                                                         ("status", "failed_parts", "stop_reason", "quality", "map_status",
                                                          "prerequisite_trim", "notes_quality",
                                                          "game_quality", "lesson_quality", "director_quality",
                                                          "visual_quality", "canvas_quality", "render_errors", "ledger_cost_usd", "error")},
                                                        ensure_ascii=False), secrets), level)
    return 0 if summary["status"] == "ok" or summary["status"] in GRACEFUL else 1


if __name__ == "__main__":
    raise SystemExit(main())

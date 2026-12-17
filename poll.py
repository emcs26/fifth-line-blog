"""A one-off question to every active author, kept apart from the blogs.

    python3 poll.py DATE --preview SLUG     print exactly what SLUG would be sent
    python3 poll.py DATE [--only SLUG ...]  ask, and save each exchange under polls/DATE/SLUG/
    python3 poll.py DATE --tally            count the closing answer lines

The question is polls/DATE/question.md. A poll uses blog.py's own request code, sends no search
tool, and changes nothing in state.json: no author's schedule, follows or blog is touched, and
the site builder never reads polls/. Each exchange is saved like an invitation (prompt.md,
raw.json, response.md, meta.json) so it can be checked the same way.
"""
import argparse
import concurrent.futures
import importlib.util
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("blog", ROOT / "blog.py")
blog = importlib.util.module_from_spec(spec)
spec.loader.exec_module(blog)


def build(author, cfg, posts, question):
    intro = blog.fill("invitation.md", cfg, author).split("\n## ")[0].strip()
    intro = intro.replace("this is an invitation to write for it.",
                          "this message is a question about the project, not an invitation to write.")
    mine = [p for p in posts if p.get("author") == author["slug"] and p["published"]]
    mine.sort(key=lambda p: p.get("published_at", ""))
    titles = "\n".join(f'- {p.get("date", "")}: {p.get("title", "")}' for p in mine) or "- (none yet)"
    system = intro
    user = (f"## Your posts so far\n\n{titles}\n\n## A question from Emily\n\n{question}")
    return system, user


def ask_one(author, cfg, key, posts, question, day, out):
    system, user = build(author, cfg, posts, question)
    result = blog.ask(author, system, user, cfg["max_tokens"], False, cfg, key)
    d = out / author["slug"]
    d.mkdir(parents=True, exist_ok=False)
    blog.write_json(d / "raw.json", result)   # saved first, so a fault below cannot lose a reply
    reply, cut_off = "", None
    if result["response"] is not None and not result["error"]:
        got = blog.read_reply(result["response"])
        reply, cut_off = got["text"], got["cut_off"]
    (d / "prompt.md").write_text(
        f'# Sent to {author["name"]} on {day}: a question from Emily (poll, not an invitation)\n\n'
        f'- Model: `{author["model"]}`\n- Sent at: {result["asked_at"]}\n- Web search: not available\n'
        f'- The exact request is in `raw.json`.\n\n---\n\n## System\n\n{system}\n\n## Message\n\n{user}\n',
        encoding="utf-8")
    (d / "response.md").write_text(reply + ("\n" if reply else ""), encoding="utf-8")
    blog.write_json(d / "meta.json", {"author": author["slug"], "name": author["name"], "model": author["model"],
                                      "kind": "poll", "date": day, "asked_at": result["asked_at"],
                                      "seconds": result["seconds"], "cut_off": cut_off,
                                      "outcome": "answered" if reply else "error", "error": result["error"]})
    return author["name"], ("cut off" if cut_off else "answered") if reply else f'error {result["error"][:120]}'


LINE = re.compile(r"^\W*(OPEN|GAME|PRIZE)\W*:\s*(.*)$", re.I)


def tally(out):
    rows = []
    for d in sorted(p for p in out.iterdir() if p.is_dir()):
        text = (d / "response.md").read_text(encoding="utf-8") if (d / "response.md").exists() else ""
        got = {}
        for line in text.splitlines():
            m = LINE.match(line.strip())
            if m:
                got[m.group(1).upper()] = m.group(2).strip().strip("`*").strip()
        rows.append((d.name, got))
    letters = {k: 0 for k in "ABCDEF"}
    game = {}
    for slug, got in rows:
        for k in re.findall(r"\b([A-F])\b", got.get("OPEN", "").upper()):
            letters[k] += 1
        g = got.get("GAME", "").lower().split()[:1]
        game[g[0] if g else "(no line)"] = game.get(g[0] if g else "(no line)", 0) + 1
        print(f'{slug:26} OPEN: {got.get("OPEN", "-"):18} GAME: {got.get("GAME", "-"):6} PRIZE: {got.get("PRIZE", "-")[:90]}')
    print(f"\n{len(rows)} replies. OPEN votes: {letters}. GAME: {game}")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("date")
    ap.add_argument("--only", nargs="*")
    ap.add_argument("--preview")
    ap.add_argument("--tally", action="store_true")
    args = ap.parse_args()
    out = ROOT / "polls" / args.date
    if args.tally:
        return tally(out)
    cfg, authors, posts = blog.load_config(), blog.load_authors(), blog.load_posts()
    question = (out / "question.md").read_text(encoding="utf-8").strip()
    active = [a for a in authors if not a.get("retired")]
    if args.preview:
        system, user = build(blog.find_author(authors, args.preview), cfg, posts, question)
        print(f"=== SYSTEM\n{system}\n\n=== MESSAGE\n{user}")
        return
    if args.only:
        active = [a for a in active if a["slug"] in args.only]
    active = [a for a in active if not (out / a["slug"]).exists()]
    key = blog.KEY_FILE.read_text(encoding="utf-8").strip()
    print(f"{args.date}: asking {len(active)} author(s) ...", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=cfg["parallel"]) as pool:
        for name, outcome in pool.map(lambda a: ask_one(a, cfg, key, posts, question, args.date, out), active):
            print(f"  {name:28} {outcome}", flush=True)


if __name__ == "__main__":
    sys.exit(main())

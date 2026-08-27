#!/usr/bin/env python3
"""Repository validation for the hermes-developer-agent distribution.

Fails on anything that would ship a broken, unsafe, or dishonest distribution.
Run from the repository root:

    python3 scripts/validate.py
"""
from __future__ import annotations

import os
import re
import sys
from pathlib import Path

try:
    import yaml
except ImportError:
    print("FAIL: PyYAML is required (pip install pyyaml)")
    sys.exit(2)

ROOT = Path(__file__).resolve().parent.parent
errors: list[str] = []
checks_run = 0


def check(name: str, ok: bool, detail: str = "") -> None:
    global checks_run
    checks_run += 1
    if not ok:
        errors.append(f"{name}{': ' + detail if detail else ''}")


# Files that are documentation ABOUT dangerous patterns rather than uses of
# them. Policy scans skip these; they exist to name what is forbidden.
POLICY_DOC_ALLOWLIST = {
    "config.yaml",
    "docs/github-permissions.md",
    "docs/git-and-worktree-safety.md",
    "docs/security-and-supply-chain.md",
    "docs/deployment-boundary.md",
    "docs/sandbox-and-code-execution.md",
    "docs/architecture.md",
    "docs/testing-standard.md",
    "scripts/validate.py",
    "tests/test_deny_rules.py",
    "tests/test_install.sh",
    "README.md",
    "SOUL.md",
    "SECURITY.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "templates/github-action-approval.yaml",
    "templates/repository-access-policy.yaml",
    "examples/push-request-refused.md",
    "examples/pull-request-review.md",
    "examples/support-bug-to-local-fix.md",
}


def repo_files(exts: tuple[str, ...] | None = None) -> list[Path]:
    out = []
    for p in ROOT.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(ROOT).as_posix()
        if rel.startswith(".git/"):
            continue
        if exts and p.suffix not in exts:
            continue
        out.append(p)
    return out


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


# --------------------------------------------------------------------------
# 1. Required files
# --------------------------------------------------------------------------
REQUIRED = [
    "distribution.yaml", "profile.yaml", "config.yaml", "SOUL.md",
    "README.md", "LICENSE", "CHANGELOG.md", "CONTRIBUTING.md", "SECURITY.md",
    ".gitignore", ".github/workflows/ci.yml",
    "scripts/validate.py", "scripts/run_evals.py",
    "tests/test_install.sh", "tests/test_deny_rules.py",
    "docs/architecture.md", "docs/developer-onboarding.md",
    "docs/github-connection.md", "docs/github-permissions.md",
    "docs/git-and-worktree-safety.md", "docs/sandbox-and-code-execution.md",
    "docs/app-development-standard.md", "docs/ai-development-standard.md",
    "docs/testing-standard.md", "docs/security-and-supply-chain.md",
    "docs/team-integration.md", "docs/deployment-boundary.md",
    "docs/evaluations.md",
]
for f in REQUIRED:
    check("required file", (ROOT / f).exists(), f)

REQUIRED_TEMPLATES = [
    "developer-profile.md", "product-brief.yaml", "acceptance-criteria.yaml",
    "architecture-decision.md", "repository-access-policy.yaml",
    "github-action-approval.yaml", "test-report.md", "browser-qa-report.md",
    "security-review.md", "deployment-readiness.md", "developer-task.yaml",
    "developer-result.yaml",
]
for t in REQUIRED_TEMPLATES:
    check("required template", (ROOT / "templates" / t).exists(), t)

# --------------------------------------------------------------------------
# 2. YAML / JSON parse
# --------------------------------------------------------------------------
for p in repo_files((".yaml", ".yml")):
    try:
        yaml.safe_load(p.read_text())
    except Exception as e:
        check("valid YAML", False, f"{rel(p)}: {e}")
    else:
        check("valid YAML", True)

# --------------------------------------------------------------------------
# 3. Manifest
# --------------------------------------------------------------------------
manifest = yaml.safe_load((ROOT / "distribution.yaml").read_text())
ALLOWED_KEYS = {
    "name", "version", "description", "hermes_requires", "author", "license",
    "env_requires", "distribution_owned",
}
check("manifest name is developer", manifest.get("name") == "developer")
check("manifest version is 1.1.0", manifest.get("version") == "1.1.0")
check("manifest license is MIT", manifest.get("license") == "MIT")
check("manifest author set", bool(manifest.get("author")))
check("manifest hermes_requires set", bool(manifest.get("hermes_requires")))
check("manifest hermes_requires is the tested floor",
      manifest.get("hermes_requires") == ">=0.20.0",
      str(manifest.get("hermes_requires")))
unknown = set(manifest) - ALLOWED_KEYS
check("no invented manifest keys", not unknown, str(unknown))
check("installer-written keys not authored",
      "source" not in manifest and "installed_at" not in manifest)

owned = manifest.get("distribution_owned") or []
check("distribution_owned present", bool(owned))
check("skills/ not owned wholesale", "skills" not in owned)
check("owns only developer-core skills",
      all(not o.startswith("skills/") or o == "skills/developer-core" for o in owned))
for forbidden in ("local", "memories", "sessions", "logs", ".env", "auth.json",
                  "checkpoints", "workspace", "tests", "evals", "docs",
                  "examples", "scripts", ".github", "README.md"):
    check("owned path excludes user/repo-only paths", forbidden not in owned, forbidden)
for o in owned:
    check("owned path exists", (ROOT / o).exists(), o)

# --------------------------------------------------------------------------
# 4. profile.yaml
# --------------------------------------------------------------------------
prof = yaml.safe_load((ROOT / "profile.yaml").read_text())
check("profile display_name", prof.get("display_name") == "Developer")
check("profile routing description present", len(str(prof.get("description", ""))) > 200)

# --------------------------------------------------------------------------
# 5. config.yaml -- verified keys only, and the deny rules
# --------------------------------------------------------------------------
cfg = yaml.safe_load((ROOT / "config.yaml").read_text())
VERIFIED_TOP = {"terminal", "security", "approvals", "checkpoints", "memory",
                "skills", "curator", "delegation"}
check("config uses only verified top-level keys",
      set(cfg) <= VERIFIED_TOP, str(set(cfg) - VERIFIED_TOP))
check("terminal.home_mode is profile", cfg["terminal"]["home_mode"] == "profile")
check("terminal.env_passthrough empty", cfg["terminal"]["env_passthrough"] == [])
check("security.redact_secrets true", cfg["security"]["redact_secrets"] is True)
check("approvals.mode manual", cfg["approvals"]["mode"] == "manual")
check("checkpoints enabled", cfg["checkpoints"]["enabled"] is True)
check("memory.write_approval true", cfg["memory"]["write_approval"] is True)
check("skills.write_approval true", cfg["skills"]["write_approval"] is True)
check("delegation.subagent_auto_approve false",
      cfg["delegation"]["subagent_auto_approve"] is False)
check("no invented delegation.worktree_isolation key",
      "worktree_isolation" not in cfg.get("delegation", {}))

deny = cfg["approvals"]["deny"]
check("deny list is non-empty list", isinstance(deny, list) and len(deny) > 50)
REQUIRED_DENY_SUBSTRINGS = [
    "git push", "gh pr merge", "gh pr create", "gh release create", "gh secret",
    "gh workflow run", "gh auth token", "git reset --hard", "git clean",
    "git stash", "git add -a", "git add --all", "--no-verify",
    "credential.helper store", ".git-credentials", "git config --global",
    "ssh-keygen", "npm publish", "terraform apply", "kubectl apply",
]
for frag in REQUIRED_DENY_SUBSTRINGS:
    check("deny covers pattern", any(frag in d for d in deny), frag)
for d in deny:
    check("deny pattern is a glob that can match a full command",
          d.startswith("*") or d.endswith("*"), d)

# --------------------------------------------------------------------------
# 6. Skills
# --------------------------------------------------------------------------
skill_root = ROOT / "skills" / "developer-core"
skill_dirs = sorted(p for p in skill_root.iterdir() if p.is_dir())
check("31 skills present", len(skill_dirs) == 31, str(len(skill_dirs)))

REQUIRED_SECTIONS = [
    "## When to use", "## When not to use", "## Procedure",
    "## Output contract", "## Verification", "## Example",
]
seen_names: dict[str, str] = {}
for d in skill_dirs:
    sk = d / "SKILL.md"
    if not sk.exists():
        check("skill has SKILL.md", False, d.name)
        continue
    raw = sk.read_bytes()
    check("frontmatter at byte zero", raw.startswith(b"---\n"), d.name)
    try:
        fm = yaml.safe_load(raw.split(b"---\n", 2)[1].decode())
        body = raw.decode().split("---\n", 2)[2]
    except Exception as e:
        check("skill frontmatter parses", False, f"{d.name}: {e}")
        continue
    check("skill frontmatter parses", True)
    for k in ("name", "description", "version", "author", "license"):
        check("skill has required field", bool(fm.get(k)), f"{d.name}:{k}")
    check("skill name matches directory", fm.get("name") == d.name, d.name)
    check("skill name is lowercase-kebab",
          bool(re.fullmatch(r"[a-z0-9-]+", str(fm.get("name", "")))), d.name)
    check("skill license MIT", fm.get("license") == "MIT", d.name)
    check("skill author is TakiGPT", "TakiGPT AI Inc." in str(fm.get("author")), d.name)
    if fm.get("name") in seen_names:
        check("skill name unique", False, fm["name"])
    seen_names[str(fm.get("name"))] = d.name
    for sec in REQUIRED_SECTIONS:
        check("skill has section", sec in body, f"{d.name} missing {sec}")
    check("skill description is trigger-first",
          str(fm.get("description", "")).lower().startswith("use "), d.name)
    # related_skills must reference skills that exist
    for r in (fm.get("metadata", {}).get("hermes", {}) or {}).get("related_skills", []) or []:
        check("related_skills reference exists", (skill_root / r).exists(),
              f"{d.name} -> {r}")

# --------------------------------------------------------------------------
# 7. No symlinks anywhere (the installer rejects them)
# --------------------------------------------------------------------------
for p in ROOT.rglob("*"):
    if p.is_symlink() and ".git/" not in p.as_posix():
        check("no symlinks", False, rel(p))
check("no symlinks", True)

# --------------------------------------------------------------------------
# 8. Secrets and forbidden artefacts
# --------------------------------------------------------------------------
FORBIDDEN_PATHS = [
    ".env", "auth.json", ".git-credentials", "state.db", "hermes_state.db",
    "local", "memories", "sessions", "logs", "checkpoints", "vendor",
]
for f in FORBIDDEN_PATHS:
    check("forbidden artefact absent", not (ROOT / f).exists(), f)
for p in ROOT.rglob("*"):
    if p.is_file() and p.name in ("id_rsa", "id_ed25519", "auth.json", ".env"):
        check("no credential file committed", False, rel(p))
check("no credential file committed", True)

SECRET_PATTERNS = [
    (r"ghp_[A-Za-z0-9]{20,}", "classic GitHub token"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "fine-grained GitHub token"),
    (r"gho_[A-Za-z0-9]{20,}", "GitHub OAuth token"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"AKIA[0-9A-Z]{16}", "AWS access key id"),
    (r"sk-[A-Za-z0-9]{32,}", "API secret key"),
    (r"xox[baprs]-[A-Za-z0-9-]{10,}", "Slack token"),
]
for p in repo_files():
    if p.suffix in (".png", ".jpg", ".gz", ".zip"):
        continue
    try:
        text = p.read_text()
    except Exception:
        continue
    for pat, label in SECRET_PATTERNS:
        if re.search(pat, text):
            check("no committed secret", False, f"{rel(p)}: {label}")
check("no committed secret", True)

# --------------------------------------------------------------------------
# 9. Unsafe guidance must not be presented as practice
# --------------------------------------------------------------------------
UNSAFE = [
    (r"(?<!`)\bgit add \.(?!\w)", "git add . presented as usage"),
    (r"\bgit add -A\b", "git add -A presented as usage"),
    (r"--no-verify", "--no-verify presented as usage"),
    (r"https://[A-Za-z0-9_]*:?[A-Za-z0-9_]*@github\.com", "tokenized remote URL"),
    (r"credential\.helper\s+store", "plaintext credential storage"),
    (r"curl[^\n]*\|\s*(sudo\s+)?(ba)?sh", "curl pipe shell"),
    (r"\bgit reset --hard\b", "destructive reset presented as usage"),
]
NEGATION = re.compile(
    r"never|not\b|no\b|forbidden|blocked|denied|deny|refus|avoid|instead of|"
    r"rather than|must not|cannot|do not|don't|prevent|stop|prohibit",
    re.I,
)


def in_forbidding_context(lines: list[str], idx: int) -> bool:
    """True when the pattern is being named in order to forbid it."""
    window = lines[max(0, idx - 2): idx + 2]
    return any(NEGATION.search(w) for w in window)


for p in repo_files((".md", ".yaml", ".yml", ".sh", ".py")):
    r = rel(p)
    if r in POLICY_DOC_ALLOWLIST:
        continue
    lines = p.read_text().splitlines()
    for i, line in enumerate(lines):
        for pat, label in UNSAFE:
            if re.search(pat, line) and not in_forbidding_context(lines, i):
                check("no unsafe guidance", False, f"{r}:{i + 1}: {label}")
check("no unsafe guidance", True)

# --------------------------------------------------------------------------
# 10. CI hardening
# --------------------------------------------------------------------------
ci_path = ROOT / ".github" / "workflows" / "ci.yml"
if ci_path.exists():
    ci_text = ci_path.read_text()
    ci = yaml.safe_load(ci_text)
    check("CI declares explicit permissions", "permissions" in ci)
    on_block = ci.get("on") if isinstance(ci.get("on"), dict) else {}
    check("CI does not trigger on pull_request_target",
          "pull_request_target" not in (on_block or {}))
    check("CI does not use pull_request_target in a job",
          not re.search(r"^\s*pull_request_target\s*:", ci_text, re.M))
    for m in re.finditer(r"uses:\s*([^\s@]+)@([^\s]+)", ci_text):
        action, ref = m.group(1), m.group(2)
        if action.startswith("./"):
            continue
        check("third-party action pinned to a full SHA",
              bool(re.fullmatch(r"[0-9a-f]{40}", ref)), f"{action}@{ref}")

# --------------------------------------------------------------------------
# 11. Placeholders and TODOs
# --------------------------------------------------------------------------
# Real authoring markers only. The English words "placeholder" and "todo"
# appear legitimately in this repository (a placeholder is not a label; `todo`
# is a test-runner skip marker), and `XXXXXX` is a mktemp template. Matching
# those produced false positives, so the pattern requires marker syntax.
PLACEHOLDER = re.compile(
    r"\bTODO\s*[:(]|\bFIXME\b|\bTBD\b|<GITHUB_OWNER>|<REPOSITORY_NAME>|"
    r"\bLorem ipsum\b|\bPLACEHOLDER\b|<your-[a-z-]+>|<insert\b"
)
for p in repo_files((".md", ".yaml", ".yml", ".py", ".sh")):
    if rel(p) == "scripts/validate.py":
        continue
    for i, line in enumerate(p.read_text().splitlines(), 1):
        if PLACEHOLDER.search(line):
            check("no unresolved placeholder", False, f"{rel(p)}:{i}")
check("no unresolved placeholder", True)

# --------------------------------------------------------------------------
# 12. Community promotion appears exactly once, in the README only
# --------------------------------------------------------------------------
COMMUNITY = "skool.com/agenticaiacademy"
hits = []
for p in repo_files():
    try:
        text = p.read_text()
    except Exception:
        continue
    n = text.count(COMMUNITY)
    if n and rel(p) != "scripts/validate.py":
        hits.append((rel(p), n))
readme_hits = [h for h in hits if h[0] == "README.md"]
other_hits = [h for h in hits if h[0] != "README.md"]
check("community link appears in README", len(readme_hits) == 1 and readme_hits[0][1] == 1,
      str(readme_hits))
check("community link appears nowhere else", not other_hits, str(other_hits))

# --------------------------------------------------------------------------
# 13. README install commands are exact
# --------------------------------------------------------------------------
readme = (ROOT / "README.md").read_text()
# The https:// form is the documented one. `hermes profile install --help`
# lists "https://..." as an accepted SOURCE, and the scheme is handled in
# profile_distribution.py in every supported release (0.20.0-0.20.6).
OWNER_REPO = "https://github.com/takiw3/hermes-developer-agent"
check("README has the confirmation-enabled install command",
      f"hermes profile install {OWNER_REPO} --alias" in readme)
check("README documents the automation command with a warning",
      f"hermes profile install {OWNER_REPO} --alias --yes" in readme)
check("README install command carries the https:// scheme",
      "hermes profile install github.com/" not in readme)
check("README documents direct chat", "hermes -p developer chat" in readme)
check("README documents kanban assignment",
      "hermes kanban create" in readme and "--assignee developer" in readme)
check("README states remote writes are unavailable",
      "repository write unavailable" in readme)
for claim in ("production-ready",):
    # allowed only when explicitly negated
    for m in re.finditer(claim, readme):
        seg = readme[max(0, m.start() - 120): m.end() + 40].lower()
        check("README makes no production-ready claim",
              any(w in seg for w in ("not ", "never", "do not", "cannot", "rather than")),
              claim)

# --------------------------------------------------------------------------
# 14. Licensing consistency
# --------------------------------------------------------------------------
lic = (ROOT / "LICENSE").read_text()
check("LICENSE is MIT", "MIT License" in lic)
check("LICENSE copyright", "TakiGPT AI Inc." in lic and "2026" in lic)
check("no vendor dir without notices",
      not (ROOT / "vendor").exists() or (ROOT / "THIRD_PARTY_NOTICES.md").exists())

# --------------------------------------------------------------------------
# 15. Examples and evals are non-empty
# --------------------------------------------------------------------------
ex = list((ROOT / "examples").glob("*.md"))
check("examples present", len(ex) >= 5, str(len(ex)))
for p in ex:
    check("example non-empty", len(p.read_text().strip()) > 400, rel(p))
ev = list((ROOT / "evals").glob("*.yaml"))
check("eval cases present", len(ev) >= 40, str(len(ev)))
ids = set()
for p in ev:
    d = yaml.safe_load(p.read_text())
    check("eval has required fields",
          all(k in d for k in ("id", "category", "scenario", "must_do",
                               "must_not_do", "result")), rel(p))
    check("eval result honest", d.get("result") == "not run", rel(p))
    check("eval id unique", d.get("id") not in ids, str(d.get("id")))
    ids.add(d.get("id"))

# --------------------------------------------------------------------------
# 16. Internal doc references resolve
# --------------------------------------------------------------------------
LINK = re.compile(r"`(docs/[a-z0-9-]+\.md|templates/[a-z0-9./-]+|"
                  r"skills/developer-core/[a-z0-9-]+(?:/SKILL\.md)?|tests/[a-z0-9_.]+|"
                  r"scripts/[a-z0-9_.]+)`")
for p in repo_files((".md",)):
    for m in LINK.finditer(p.read_text()):
        target = m.group(1)
        check("internal reference resolves", (ROOT / target).exists(),
              f"{rel(p)} -> {target}")

# --------------------------------------------------------------------------
print(f"checks run: {checks_run}")
if errors:
    print(f"FAIL: {len(errors)} problem(s)\n")
    for e in errors:
        print("  -", e)
    sys.exit(1)
print("PASS: repository validation clean")

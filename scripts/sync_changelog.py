#!/usr/bin/env python3
"""
从官方网站公开接口 (https://cq3remake.app/api/v1/releases) 同步面向玩家的
客户端版本更新日志至 CHANGELOG.md，并自动刷新 README.md / README_EN.md 中的
最新版本徽章。

用法:
    python scripts/sync_changelog.py
"""

from __future__ import annotations

import json
import re
import sys
import urllib.request
from datetime import datetime, timezone, timedelta
from pathlib import Path

API_URL = "https://cq3remake.app/api/v1/releases"
REPO_ROOT = Path(__file__).resolve().parent.parent
CHANGELOG_PATH = REPO_ROOT / "CHANGELOG.md"
README_ZH_PATH = REPO_ROOT / "README.md"
README_EN_PATH = REPO_ROOT / "README_EN.md"

CST = timezone(timedelta(hours=8))


def fetch_releases() -> list[dict]:
    req = urllib.request.Request(
        API_URL,
        headers={
            "User-Agent": "mir3-remake-changelog-sync/1.0 (+https://github.com/goodgod-git/mir3-remake)",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    releases = data.get("releases", [])
    visible = [
        r
        for r in releases
        if r.get("platform") == "win_x64" and r.get("status") == "available"
    ]
    visible.sort(key=lambda r: r.get("published_at") or "", reverse=True)
    return visible


def format_date(iso_str: str) -> str:
    if not iso_str:
        return "未知日期"
    try:
        dt = datetime.fromisoformat(iso_str.replace("Z", "+00:00")).astimezone(CST)
        return dt.strftime("%Y-%m-%d")
    except ValueError:
        return iso_str[:10]


def normalize_changelog_lines(raw_md: str) -> list[str]:
    text = (raw_md or "").replace("\r\n", "\n").strip()
    if not text:
        return ["- 常规体验优化与稳定性提升。"]
    lines = []
    for line in text.split("\n"):
        stripped = line.strip()
        if not stripped:
            continue
        if stripped.startswith(("- ", "* ")):
            lines.append(stripped)
        else:
            lines.append(f"- {stripped}")
    return lines


def render_changelog(releases: list[dict]) -> str:
    latest = releases[0] if releases else {}
    latest_ver = latest.get("version", "1.0.0")
    latest_date = format_date(latest.get("published_at", ""))

    out: list[str] = [
        "# 版本更新日志（Changelog）",
        "",
        "> 本日志与官方网站 **[cq3remake.app/download](https://cq3remake.app/download)** 保持实时同步，仅记录面向玩家的玩法修复、画面提升与体验优化。",
        f"> 当前最新正式版：**`v{latest_ver}`**（发布日期：{latest_date}） · [前往官网下载最新客户端](https://cq3remake.app/download) · [加入 Discord 频道](https://discord.gg/N2AdmjzYf)",
        "",
        "---",
        "",
    ]

    for idx, item in enumerate(releases):
        ver = item.get("version", "unknown")
        pub_date = format_date(item.get("published_at", ""))
        title = item.get("title", f"传奇3 重制客户端 v{ver}")
        badge = " `最新`" if idx == 0 else ""
        out.append(f"## v{ver}{badge} — {pub_date}")
        out.append("")
        out.append(f"**{title}** · 支持系统：Windows 7 / 10 / 11（64位）")
        out.append("")
        out.extend(normalize_changelog_lines(item.get("changelog_md", "")))
        out.append("")

    out.extend(
        [
            "---",
            "",
            "想第一时间获取新版推送或反馈游玩问题？欢迎访问官网 [cq3remake.app](https://cq3remake.app) 或加入 [Discord 官方频道](https://discord.gg/N2AdmjzYf)。",
            "",
        ]
    )
    return "\n".join(out)


def update_readme_version(path: Path, version: str, pub_date: str) -> None:
    if not path.exists():
        return
    content = path.read_text(encoding="utf-8")
    updated = re.sub(
        r"(<!-- LATEST_VERSION_BADGE:START -->).*?(<!-- LATEST_VERSION_BADGE:END -->)",
        (
            r"\1"
            f'<a href="https://cq3remake.app/download">'
            f'<img src="https://img.shields.io/badge/Latest_Release-v{version}-d9b76a?style=for-the-badge" alt="Latest Release v{version}">'
            f"</a>"
            r"\2"
        ),
        content,
        flags=re.DOTALL,
    )
    updated = re.sub(
        r"(<!-- LATEST_VERSION_TEXT:START -->).*?(<!-- LATEST_VERSION_TEXT:END -->)",
        rf"\1`v{version}`（{pub_date}）\2",
        updated,
        flags=re.DOTALL,
    )
    updated = re.sub(
        r"(<!-- LATEST_VERSION_TEXT_EN:START -->).*?(<!-- LATEST_VERSION_TEXT_EN:END -->)",
        rf"\1`v{version}` ({pub_date})\2",
        updated,
        flags=re.DOTALL,
    )
    if updated != content:
        path.write_text(updated, encoding="utf-8", newline="\n")


def main() -> int:
    releases = fetch_releases()
    if not releases:
        print("No published win_x64 releases found from API.", file=sys.stderr)
        return 1

    latest_ver = releases[0].get("version", "1.0.0")
    latest_date = format_date(releases[0].get("published_at", ""))

    CHANGELOG_PATH.write_text(render_changelog(releases), encoding="utf-8", newline="\n")
    update_readme_version(README_ZH_PATH, latest_ver, latest_date)
    update_readme_version(README_EN_PATH, latest_ver, latest_date)

    print(f"Synced {len(releases)} releases. Latest: v{latest_ver} ({latest_date})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

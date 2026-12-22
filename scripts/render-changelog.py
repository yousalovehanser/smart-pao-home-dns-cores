#!/usr/bin/env python3
"""根据 manifest.json 生成仓库中文更新日志和 Release 说明。"""

import json
import re
import sys

ORDER = [
    ("agh", "AdGuard Home"),
    ("mosdns", "MosDNS"),
    ("smartdns", "SmartDNS"),
]

README_START = "<!-- BEGIN CORES CHANGELOG -->"
README_END = "<!-- END CORES CHANGELOG -->"


def render_section(key: str, fallback_name: str, entry: dict, heading_prefix: str) -> list[str]:
    name = entry.get("name") or fallback_name
    tag = entry.get("tag") or "未知版本"
    lines = [f"{heading_prefix} {name}（{tag}）", ""]
    if entry.get("source"):
        lines.append(f"- 来源：`{entry['source']}`")
    if entry.get("published_at"):
        lines.append(f"- 上游发布时间：`{entry['published_at']}`")
    if entry.get("release_url"):
        lines.append(f"- 发布页面：{entry['release_url']}")
    if entry.get("note"):
        lines.append(f"- 说明：{entry['note']}")
    lines.append("")
    lines.append("**中文更新日志：**")
    lines.append("")
    changelog = entry.get("changelog") or ["暂未提供中文更新日志，请查看发布页面。"]
    for item in changelog:
        lines.append(f"- {item}")
    lines.append("")
    return lines


def main() -> int:
    if len(sys.argv) != 5:
        print(
            "usage: render-changelog.py <manifest.json> <CHANGELOG.md> <release-notes.md> <README.md>",
            file=sys.stderr,
        )
        return 2
    manifest_path, changelog_path, release_path, readme_path = sys.argv[1:5]
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    cores = manifest.get("cores") or {}

    header = [
        "# Smart Pao Home DNS 核心中文更新日志",
        "",
        f"> 仓库清单更新时间：`{manifest.get('generated_at', '未知')}`  ",
        f"> Release 标签：`{manifest.get('release_tag', 'cores-latest')}`  ",
        "> 二进制仓库：https://github.com/yousalovehanser/smart-pao-home-dns-cores",
        "",
    ]
    changelog_lines = list(header)
    release_lines = list(header)
    readme_lines = ["## 核心中文更新日志", ""]

    for key, fallback in ORDER:
        entry = cores.get(key) or {}
        changelog_lines.extend(render_section(key, fallback, entry, "##"))
        release_lines.extend(render_section(key, fallback, entry, "##"))
        readme_lines.extend(render_section(key, fallback, entry, "###"))

    with open(changelog_path, "w", encoding="utf-8") as f:
        f.write("\n".join(changelog_lines).rstrip() + "\n")
    with open(release_path, "w", encoding="utf-8") as f:
        f.write("\n".join(release_lines).rstrip() + "\n")

    try:
        with open(readme_path, "r", encoding="utf-8") as f:
            readme = f.read()
    except FileNotFoundError:
        readme = ""
    block = "\n".join(readme_lines).rstrip()
    pattern = re.compile(re.escape(README_START) + r".*?" + re.escape(README_END), re.S)
    if pattern.search(readme):
        readme = pattern.sub(
            README_START + "\n" + block + "\n\n" + README_END, readme, count=1
        )
    else:
        readme = readme.rstrip() + "\n\n" + README_START + "\n" + block + "\n\n" + README_END + "\n"
    with open(readme_path, "w", encoding="utf-8") as f:
        f.write(readme)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
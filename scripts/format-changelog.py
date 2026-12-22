#!/usr/bin/env python3
"""把上游 Release 说明整理成中文更新日志 JSON 数组。"""

import html
import json
import re
import sys
import time
import urllib.parse
import urllib.request

SKIP_HEADINGS = {
    "更新内容",
    "what's changed",
    "new contributors",
    "full changelog",
    "contributors",
    "changes",
    "changelog",
    "welcome",
    "欢迎参与贡献",
    "贡献请加qq群",
    "smartdns帮助文档",
    "非静态版本下载",
    "apk包安装方法",
}

SKIP_PREFIXES = (
    "full changelog",
    "what's changed",
    "new contributors",
    "欢迎参与贡献",
    "贡献请加qq群",
    "smartdns帮助文档",
    "非静态版本下载",
    "apk包安装方法",
    "https://",
    "http://",
)


def has_chinese(text: str) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", text))


def clean_text(text: str) -> str:
    text = html.unescape(text or "")
    text = re.sub(r"(?i)<\s*(br|/p|/li|/div|/h[1-6])\s*>", "\n", text)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"@[A-Za-z0-9_.-]+", "", text)
    text = re.sub(r"https?://\S+", "", text)
    text = text.replace("`", "").replace("**", "").replace("__", "")
    return text


def extract_lines(body: str) -> list[str]:
    cleaned = clean_text(body)
    lines: list[str] = []
    seen: set[str] = set()
    for raw_line in cleaned.splitlines():
        line = re.sub(r"\s+", " ", raw_line).strip()
        if not line:
            continue
        line = re.sub(r"^[#>*•\-]+\s*", "", line).strip()
        line = re.sub(r"^\d+[.、)]\s*", "", line).strip()
        if not line:
            continue
        lower = line.lower().strip(" :：")
        if lower in SKIP_HEADINGS or lower.startswith(SKIP_PREFIXES):
            continue
        if lower.endswith("更新内容") or lower.startswith("更新内容"):
            continue
        if re.fullmatch(r"[\W_]+", line):
            continue
        if len(line) > 220:
            line = line[:217] + "..."
        if line not in seen:
            seen.add(line)
            lines.append(line)
        if len(lines) >= 8:
            break
    return lines


def translate_google(text: str) -> str:
    url = (
        "https://translate.googleapis.com/translate_a/single"
        "?client=gtx&sl=auto&tl=zh-CN&dt=t&q="
        + urllib.parse.quote(text)
    )
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(req, timeout=20) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    parts = [item[0] for item in data[0] if item and item[0]]
    return "".join(parts).strip()


def ensure_chinese(line: str) -> str:
    if has_chinese(line):
        return line
    for attempt in range(3):
        try:
            translated = translate_google(line)
            if translated:
                return translated
        except Exception:
            time.sleep(1 + attempt)
    return "（自动翻译暂不可用，请查看发布页面）" + line


def main() -> int:
    if len(sys.argv) != 3:
        print("usage: format-changelog.py <body-file> <out-json>", file=sys.stderr)
        return 2
    body_path, out_path = sys.argv[1], sys.argv[2]
    with open(body_path, "r", encoding="utf-8", errors="replace") as f:
        body = f.read()
    lines = extract_lines(body)
    if not lines:
        lines = ["上游暂未提供详细更新说明，请点击“查看发布页面”了解完整内容。"]
    if any(has_chinese(line) for line in lines):
        # 上游已有中文摘要时，不再混入自动生成的英文 PR 条目。
        zh_lines = [line for line in lines if has_chinese(line)]
    else:
        zh_lines = [ensure_chinese(line) for line in lines]
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(zh_lines, f, ensure_ascii=False, indent=2)
        f.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
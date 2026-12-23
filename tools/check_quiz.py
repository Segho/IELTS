#!/usr/bin/env python3
"""出卷自检脚本。

用法：
    python tools/check_quiz.py quiz/X-补丁/可数性与a-an/可数性与a-an-1.html
    python tools/check_quiz.py --all          # 检查 quiz/ 下所有卷

它只做机械判断，不做教学判断。教学规则见 README 第五节。
解析报告（*解析.html）只做轻量检查，不出题量类结论。
"""

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
QUIZ = ROOT / "quiz"

ANSWER_LEAK = ["参考答案", "正确答案", "标准答案", "答案：", "解析：", "应填", "答案是"]
TOPIC_MIN_RATIO = 0.40          # 单一考点最多占 40%
TRANSLATION_MIN_RATIO = 1 / 3   # 中译英不低于 1/3
MIN_QUESTIONS = 15

# 已结案的历史卷不追溯（2026-12-15 之前出的卷）
GRANDFATHERED = (
    "P1-骨架&主谓一致",
    "D-诊断/综合诊断-1",
)


def rel(p: Path) -> str:
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def check_location(path: Path) -> list[str]:
    errs = []
    try:
        parts = path.relative_to(QUIZ).parts
    except ValueError:
        return [f"[L01] 不在 quiz/ 目录下：{rel(path)}"]

    if len(parts) < 2:
        errs.append("[L01] 卷必须放在子目录里，不能直接躺在 quiz/ 下")
        return errs

    folder = parts[0]
    ok = re.match(r"^P\d+-.+", folder) or folder.startswith(("V-", "R-")) or folder in ("X-补丁", "D-诊断")
    if not ok:
        errs.append(f"[L01] 目录名不合规：{folder}（只允许 P{{n}}-名称 / V-名称 / R-名称 / X-补丁 / D-诊断）")
    if folder == "X-补丁" and len(parts) < 3:
        errs.append("[L01] X-补丁 下必须再有一层主题目录，例如 X-补丁/可数性与a-an/")
    if folder == "D-诊断" and len(parts) > 2:
        errs.append("[L01] D-诊断 下不要再建子目录，体检卷直接放平")
    if path.suffix.lower() != ".html":
        errs.append(f"[L02] quiz/ 下只允许 .html：{path.name}（md 等一律放 records/）")

    name = path.stem
    if folder.startswith("R-"):
        # 每日复现卷：卷次是日期，不走 -N 规则
        if not re.match(r"^每日复现-\d{8}(解析)?$", name):
            errs.append(f"[L03] 每日复现卷命名必须是 每日复现-YYYYMMDD.html：{path.name}")
        return errs
    if not re.search(r"-\d+$", name) and not re.search(r"-\d+解析$", name):
        errs.append(f"[L03] 卷次必须用阿拉伯数字：{path.name}（形如 名称-1.html / 名称-1解析.html）")
    if re.search(r"-[IVXLCDM]+(解析)?$", name):
        errs.append(f"[L03] 检测到罗马数字卷次：{path.name}")
    return errs


def split_sections(html: str) -> list[tuple[str, str]]:
    """返回 [(section 标题, section 正文)]。"""
    out = []
    for m in re.finditer(r"<section>(.*?)</section>", html, re.S):
        body = m.group(1)
        h = re.search(r"<h2[^>]*>(.*?)</h2>", body, re.S)
        title = re.sub(r"<[^>]+>", "", h.group(1)).strip() if h else "（无标题）"
        out.append((title, body))
    return out


def check_content(path: Path, html: str) -> list[str]:
    errs, warns = [], []

    sections = split_sections(html)
    total = len(re.findall(r'data-q="', html))
    folder = path.relative_to(QUIZ).parts[0]
    daily = folder.startswith("R-")

    if daily:
        # 每日复现卷按 README 第七节：8–15 题，不套主干卷的题量与产出占比
        if not 8 <= total <= 15:
            errs.append(f"[C01] 每日复现卷题量应为 8–15 题：{total} 题")
        warns.append("每日复现卷：豁免「题量 ≥15 / 产出 ≥1/3 / 考点 ≤40%」，另需人工确认 ≥1 中译英、≥60% 对应到期条目")
    elif total < MIN_QUESTIONS:
        errs.append(f"[C01] 题量不足：{total} 题（下限 {MIN_QUESTIONS}）")
    if not sections:
        errs.append("[C01] 找不到 <section> 结构，无法校验题型分布")

    # 产出题占比（中译英 / 改写 / 翻译 都算写整句）
    trans = 0
    for title, body in sections:
        if any(k in title for k in ("中译英", "翻译", "改写")):
            trans += len(re.findall(r'data-q="', body))
    if total and not daily:
        ratio = trans / total
        if ratio < TRANSLATION_MIN_RATIO - 1e-9:
            errs.append(
                f"[C02] 产出题占比不足：{trans}/{total} = {ratio:.0%}（要求 ≥33%）"
            )

    # 考点集中度（依赖 data-topic）；补丁卷与诊断卷天然只考一个主题，豁免
    exempt_topic = folder in ("X-补丁", "D-诊断") or folder.startswith(("V-", "R-"))
    topics = re.findall(r'data-topic="([^"]+)"', html)
    if exempt_topic:
        if not daily:
            warns.append("补丁/诊断/词汇卷：豁免「单一考点 ≤40%」校验")
    elif not topics:
        warns.append("没有 data-topic 属性，无法校验「单一考点 ≤40%」。P 主干卷必须补上")
    elif total:
        from collections import Counter
        top, cnt = Counter(topics).most_common(1)[0]
        if cnt / total > TOPIC_MIN_RATIO:
            errs.append(
                f"[C03] 考点过于集中：「{top}」占 {cnt}/{total} = {cnt/total:.0%}（上限 40%）"
            )
        if len(topics) != total:
            warns.append(f"data-topic 数量 {len(topics)} 与题数 {total} 不一致，有题没标考点")

    # 答案泄漏
    for kw in ANSWER_LEAK:
        if kw in html:
            errs.append(f"[C04] 页面疑似泄漏答案：出现「{kw}」")

    # 卷面不得出现 R-ID（会暴露考的是哪条复现）
    if re.search(r"\bR-\d{2}\b", html):
        errs.append("[N01] 卷面出现 R-ID，考生会看出考的是哪条错因；R-ID 只写进解析")

    # 外部依赖
    if re.search(r"<script[^>]+src=", html) or re.search(r"<link[^>]+href=[\"']https?:", html):
        errs.append("[C05] 存在外部脚本或样式引用，必须离线可用")
    if re.search(r"@import\s+url\(\s*[\"']?https?:", html):
        errs.append("[C05] 样式里有 @import 外链，必须离线可用")

    # 必备功能
    for kw, msg in [
        ("localStorage", "缺少本地保存（localStorage）"),
        ("复制答案", "缺少「复制答案」按钮"),
        ("清空", "缺少「清空」按钮"),
    ]:
        if kw not in html:
            warns.append(f"[C06] {msg}")

    # 复制提示必须页内显示，禁止浏览器弹窗
    if re.search(r"\balert\s*\(", html):
        errs.append("[C07] 复制答案后不得使用 alert() 弹窗，改为页内提示（#toast）")

    # Tab 在填空间跳并自动聚焦
    if ('<input' in html or '<textarea' in html) and 'data-tabfocus' not in html:
        warns.append("[C08] 缺少 Tab 填空间跳/自动聚焦脚本（<body data-tabfocus=\"1\">）")

    # 选择题必须勾选，不让手打字母
    if 'placeholder="A / B / C / D"' in html:
        warns.append("[C09] 选择题仍在用手打字母的输入框，应改为单选项（radio）勾选")

    return errs, warns


def _norm(text: str) -> str:
    """归一化：去标签、去填空下划线、去空白与标点，只留字母/数字/汉字。"""
    text = re.sub(r"<[^>]+>", " ", text)
    for a, b in (("&nbsp;", " "), ("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">")):
        text = text.replace(a, b)
    text = text.replace("_", "").lower()
    return re.sub(r"[^0-9a-z\u4e00-\u9fff]+", "", text)


def _question_texts(quiz_html: str) -> list[str]:
    """按题抽取原题文本：优先 stem，其次 para，其次 qtext。"""
    out, seen = [], set()

    def add(text: str) -> None:
        key = _norm(text)
        if key and key not in seen:
            seen.add(key)
            out.append(text)

    for block in re.split(r'<div class="q"', quiz_html)[1:]:
        for cls in ("stem", "para", "qtext"):
            m = re.search(r'<[a-z]+ class="%s"[^>]*>(.*?)</[a-z]+>' % cls, block, re.S)
            if m:
                add(m.group(1))
                break
    # 段落改错的原段可能写在 .q 之外
    for m in re.finditer(r'<div class="para">(.*?)</div>', quiz_html, re.S):
        add(m.group(1))
    return out


def check_independence(analysis: Path, html: str) -> list[str]:
    """解析必须可独立学习：原卷每一题的题干都要原样出现在解析里。"""
    quiz = analysis.with_name(analysis.name.replace("解析", ""))
    if not quiz.is_file():
        return []
    texts = [t for t in _question_texts(quiz.read_text(encoding="utf-8", errors="replace"))
             if len(_norm(t)) >= 8
             and not re.sub(r"<[^>]+>", "", t).strip().endswith(("：", ":"))]
    if not texts:
        return []
    body = _norm(html)
    missing = [t for t in texts if _norm(t) not in body]
    if not missing:
        return []
    sample = re.sub(r"<[^>]+>", "", missing[0]).strip()[:28]
    return [f"[A03] 解析缺 {len(missing)} / {len(texts)} 处原题，不能独立学习（例：「{sample}」）"]


def check_card_count(analysis: Path, html: str) -> list[str]:
    """[A04] 卡片数与题数不一致 → WARN（选择题可能合并成一张卡，需人工确认没漏批）。"""
    quiz = analysis.with_name(analysis.name.replace("解析", ""))
    if not quiz.is_file():
        return []
    qn = len(re.findall(r'data-q="', quiz.read_text(encoding="utf-8", errors="replace")))
    cn = len(re.findall(r'<div class="card">', html))
    if qn and cn != qn:
        return [f"[A04] 解析卡片 {cn} 张 / 卷面 {qn} 题，数量不一致，确认是否漏批（选择题可合并）"]
    return []


def check_tree() -> list[str]:
    """[L02] quiz/ 下只允许 .html。"""
    errs = []
    for p in QUIZ.rglob("*"):
        if p.is_file() and p.suffix.lower() != ".html":
            errs.append(f"[L02] quiz/ 下只允许 .html：{rel(p)}（md 等一律放 records/）")
    return errs


def check_analysis(html: str) -> list[str]:
    """解析报告：每张题卡必须带原题（stem / q-cn / para / orig 之一）+ 右侧结论栏。"""
    errs = []
    if "<aside" not in html:
        errs.append("[A02] 缺少右侧结论栏（<aside>）：必须有核心结论 / 缺陷 / 下一步")
    markers = ('class="stem"', 'class="q-cn"', 'class="para"', 'class="orig"')
    starts = [m.start() for m in re.finditer(r'<div class="card">', html)]
    if not starts:
        return ['[A01] 解析里找不到题目卡片（<div class="card">），无法核对原题']
    for i, s in enumerate(starts):
        e = starts[i + 1] if i + 1 < len(starts) else len(html)
        if not any(m in html[s:e] for m in markers):
            errs.append(f'[A01] 第 {i + 1} 张卡片缺少题干/原段（需含 stem / q-cn / para / orig 之一）')
    return errs


def check(path: Path) -> bool:
    print(f"\n=== {rel(path)} ===")
    if not path.is_file():
        print("  [FAIL] 文件不存在")
        return False

    html = path.read_text(encoding="utf-8", errors="replace")
    errs = check_location(path)

    if "解析" in path.stem:
        print("  解析报告：路径 + 原题完整性 + 可独立学习 + 卡片数")
        errs += check_analysis(html)
        errs += check_independence(path, html)
        warns = check_card_count(path, html)
    else:
        e, warns = check_content(path, html)
        errs += e

    posix = path.as_posix()
    if any(("quiz/" + g) in posix for g in GRANDFATHERED):
        warns = [f"历史卷不追溯 · {m}" for m in errs] + warns
        errs = []

    for m in errs:
        print(f"  [FAIL] {m}")
    for m in warns:
        print(f"  [WARN] {m}")
    if not errs:
        print("  [PASS] 机械检查全部通过")
    return not errs

def main() -> int:
    ap = argparse.ArgumentParser(description="出卷自检")
    ap.add_argument("files", nargs="*", help="要检查的 html 路径")
    ap.add_argument("--all", action="store_true", help="检查 quiz/ 下全部卷")
    args = ap.parse_args()

    ok = True
    if args.all:
        targets = sorted(QUIZ.rglob("*.html"))
        tree_errs = check_tree()
        for m in tree_errs:
            print(f"  [FAIL] {m}")
        if tree_errs:
            ok = False
    elif args.files:
        targets = [Path(f).resolve() for f in args.files]
    else:
        ap.print_help()
        return 2

    if not targets:
        print("没有找到要检查的文件")
        return 2

    for p in targets:
        if not check(p):
            ok = False
    print("\n" + ("全部通过" if ok else "存在未通过项，请按 [FAIL] 逐条修正"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

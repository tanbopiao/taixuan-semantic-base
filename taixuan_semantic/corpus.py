"""回归语料：道德经首章逐块编码（全部来自试编码文档，逐字核对）。

来源：试编码-道德经首章-v0.1.md（零模型离线创作，验证 V0.2 耦合裁决表可判定性）。
每块给出语义元列表与期望结果，期望结果以试编码文档实测为准：
块1→1归、块2→1归、块3→0*归、块4→2归、块5→0*归、块6→2*归、块7→1归、
块8→1归（玄之又玄，枢上加枢）。
"""

from __future__ import annotations

from dataclasses import dataclass

from .states import Element


@dataclass
class CorpusBlock:
    """一个回归语料块。"""

    source: str      # 经文原句（逐字）
    elements: list[Element]
    expected_state: int
    expected_suspended: bool = False
    note: str = ""


# 道德经首章八块（试编码文档逐字）
DAODEJING_CH1: list[CorpusBlock] = [
    CorpusBlock(
        source="道可道，非常道",
        elements=[Element("道体", 1), Element("可道", 2), Element("非常道", 0)],
        expected_state=1,
        note="0＋2→1（对冲而和）；可言说与不可言说对冲，归于道体之枢",
    ),
    CorpusBlock(
        source="名可名，非常名",
        elements=[Element("本名", 1), Element("可名", 2), Element("非常名", 0)],
        expected_state=1,
        note="与块1取象同构：0＋2→1",
    ),
    CorpusBlock(
        source="无名，天地之始",
        elements=[Element("无名", 0), Element("天地", 1), Element("始", 0)],
        expected_state=0,
        note="1＋0→0*（偏敛，枢不消失）",
    ),
    CorpusBlock(
        source="有名，万物之母",
        elements=[Element("有名", 2), Element("万物", 2), Element("母", 2)],
        expected_state=2,
        note="2＋2→2；块闭合归上层枢",
    ),
    CorpusBlock(
        source="常无欲，以观其妙",
        elements=[Element("常无", 0), Element("无欲", 0), Element("观妙", 1)],
        expected_state=0,
        note="0＋0→0；0＋1→0*",
    ),
    CorpusBlock(
        source="常有欲，以观其徼",
        elements=[Element("常有", 2), Element("有欲", 2), Element("观徼", 1)],
        expected_state=2,
        note="2＋2→2；2＋1→2*",
    ),
    CorpusBlock(
        source="此两者，同出而异名，同谓之玄",
        elements=[Element("无", 0), Element("有", 2), Element("同出", 1), Element("玄", 1)],
        expected_state=1,
        note="0＋2→1（对冲归中）——裁决表「对冲相交」的直接经文证据",
    ),
    CorpusBlock(
        source="玄之又玄，众妙之门",
        elements=[Element("玄", 1), Element("又玄", 1), Element("众妙之门", 1)],
        expected_state=1,
        note="1＋1→1 枢上加枢；众妙之门亦枢",
    ),
]

# 明枢锚 27 处（基座语料层立档）：道德经 9 ＋ 太玄一方 9 ＋ 二方 9
HUB_ANCHORS: list[str] = [
    # 道德经 9
    "玄之又玄", "为无为", "守中", "道冲", "冲气以为和",
    "反者道之动", "损有余而补不足", "正言若反", "为而不争",
    # 太玄一方 9
    "中精诚", "中廉贞", "包荒以中", "得于中极", "摹法以中",
    "天地之常", "同一伦", "大文弥朴", "于谦有庆",
    # 太玄二方 9
    "中精诚（二）", "中廉贞（二）", "包荒以中（二）", "得于中极（二）", "摹法以中（二）",
    "天地之常（二）", "同一伦（二）", "大文弥朴（二）", "于谦有庆（二）",
]


def verify_corpus() -> dict:
    """跑回归语料，返回闭合报告。

    返回 {"total": n, "passed": k, "failures": [...]}。
    """
    from .couple import encode_block

    failures = []
    passed = 0
    for block in DAODEJING_CH1:
        result = encode_block(block.elements)
        ok = (result.state == block.expected_state
              and result.suspended == block.expected_suspended)
        if ok:
            passed += 1
        else:
            failures.append({
                "source": block.source,
                "expected": block.expected_state,
                "got": result.state,
                "suspended": result.suspended,
                "trace": result.trace,
            })
    return {"total": len(DAODEJING_CH1), "passed": passed, "failures": failures}

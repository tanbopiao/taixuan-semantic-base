"""五大转译模式识别器。

依据《太玄语义转译基座 V1.0》模式层（五大转译模式，由三典试编码高频归纳）：
1. 敛算子：「不X／无X」句式＝标准敛算子，显态收敛归藏。
2. 对冲共存枢象：「X而不Y」＝对冲共存，经枢而立。
3. 显发自耗：「物壮则老」＝2→0 显发自耗律。
4. 溯源归藏：「先于X／万物之宗」＝0→2 溯源归藏模式。
5. 以敛得枢：「受国之垢／后其身」＝以敛得枢 0→1。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Pattern:
    """一个转译模式。"""

    name: str
    cue: str        # 句式线索
    rule: str       # 模式含义
    example: str    # 经文例证


PATTERNS: list[Pattern] = [
    Pattern(
        name="敛算子",
        cue="「不X／无X」",
        rule="标准敛算子，显态收敛归藏（2→0 或显态归敛）",
        example="道德经「不争」「无为」系列",
    ),
    Pattern(
        name="对冲共存枢象",
        cue="「X而不Y」",
        rule="对冲共存，经枢而立（0+2→1）",
        example="「为而不争」「和光同尘」类",
    ),
    Pattern(
        name="显发自耗",
        cue="「物壮则老」",
        rule="2→0 显发自耗律：显发到极点转入敛藏",
        example="毅/强/盛/应/更五首上九直书，两典通则",
    ),
    Pattern(
        name="溯源归藏",
        cue="「先于X／万物之宗」",
        rule="0→2 溯源归藏模式：从源头生出显发",
        example="「道冲」「渊兮万物之宗」类",
    ),
    Pattern(
        name="以敛得枢",
        cue="「受国之垢／后其身」",
        rule="以敛得枢 0→1：自处卑敛反而得枢位",
        example="「江海所以能为百谷王者」类",
    ),
]


def identify(sentence: str) -> list[Pattern]:
    """按句式线索粗识别一句话命中的模式。

    这是词法层面的提示性识别，不替代语义编码；
    正式编码仍以 encode_block 的裁决表判定为准。
    """
    hits: list[Pattern] = []
    for p in PATTERNS:
        if p.name == "敛算子" and ("不" in sentence or "无" in sentence):
            hits.append(p)
        elif p.name == "对冲共存枢象" and "而不" in sentence:
            hits.append(p)
        elif p.name == "显发自耗" and ("壮" in sentence or "则老" in sentence):
            hits.append(p)
        elif p.name == "溯源归藏" and ("之宗" in sentence or "先于" in sentence):
            hits.append(p)
        elif p.name == "以敛得枢" and ("垢" in sentence or "后其身" in sentence):
            hits.append(p)
    return hits


def describe() -> str:
    """返回五大模式的说明文本。"""
    lines = ["五大转译模式（基座模式层，三典试编码高频归纳）："]
    for i, p in enumerate(PATTERNS, 1):
        lines.append(f"{i}. {p.name}：{p.cue} —— {p.rule}（例：{p.example}）")
    return "\n".join(lines)

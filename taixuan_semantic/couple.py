"""耦合裁决表与块闭合判定。

依据《太玄语义转译基座 V1.0》法则三、四、五：
- 互化铁律：0↔2 必经 1；无枢则不化。
- 耦合裁决表：同态相叠（0+0→0、2+2→2、1+1→1）；
  对冲 0+2→1；有枢参与 1+0→0*、1+2→2*；表外入悬枢 1*。
- 结合顺序：枢优先结合——块内有枢先结算枢与枢，
  再由总枢与其余义元从左到右耦合；无枢从左到右；
  带 * 结果态按原态参与、按带枢记档。
"""

from __future__ import annotations

from dataclasses import dataclass, field

from .states import Element, STATE_HUB, STATE_YANG, STATE_YIN

# 耦合裁决表：(左态, 右态) -> 结果态
RULES: dict[tuple[int, int], int] = {
    (STATE_YIN, STATE_YIN): STATE_YIN,    # 0+0→0 同敛相叠
    (STATE_YANG, STATE_YANG): STATE_YANG, # 2+2→2 同发相叠
    (STATE_HUB, STATE_HUB): STATE_HUB,    # 1+1→1 枢上加枢
    (STATE_YIN, STATE_YANG): STATE_HUB,   # 0+2→1 对冲归中
    (STATE_YANG, STATE_YIN): STATE_HUB,   # 2+0→1 对冲归中（对称）
    (STATE_HUB, STATE_YIN): STATE_YIN,    # 1+0→0* 偏敛，枢不消失
    (STATE_HUB, STATE_YANG): STATE_YANG,  # 1+2→2* 偏发，枢不消失
}

# 带 * 结果态：按原态参与、按带枢记档
STARRED = {STATE_YIN: "0*", STATE_YANG: "2*"}

SUSPENDED = "1*"  # 悬枢：表外组合或不可闭合


@dataclass
class CouplingStep:
    """一次耦合的记录。"""

    left: Element
    right: Element
    result_state: int
    starred: bool
    rule: str  # 规则说明


@dataclass
class BlockResult:
    """一个语义块的编码结果。

    state 为最终态；suspended=True 表示该块悬枢未锁（归→悬）。
    steps 记录耦合过程；hub_marks 记录带枢记档。
    """

    state: int
    suspended: bool
    steps: list[CouplingStep] = field(default_factory=list)
    hub_marks: list[str] = field(default_factory=list)
    trace: list[str] = field(default_factory=list)

    @property
    def closed(self) -> bool:
        """闭合＝非悬枢。"""
        return not self.suspended

    def serialize(self) -> str:
        """序列化输出，如「1（归）」或「1*（悬）」。"""
        base = str(self.state)
        if self.suspended:
            return f"{SUSPENDED}（悬）"
        if self.hub_marks:
            return f"{base}*（归）" if self.state in STARRED else f"{base}（归）"
        if self.state in STARRED and self.hub_marks:
            return f"{STARRED[self.state]}（归）"
        return f"{base}（归）"


def _couple_pair(left: Element, right: Element) -> tuple[int, bool, str]:
    """耦合两个语义元，返回（结果态, 是否带星, 规则说明）。"""
    key = (left.state, right.state)
    if key in RULES:
        result = RULES[key]
        starred = (left.state == STATE_HUB) != (right.state == STATE_HUB) and result != STATE_HUB
        if key == (STATE_YIN, STATE_YANG) or key == (STATE_YANG, STATE_YIN):
            rule = "0+2→1 对冲归中"
        elif left.state == STATE_HUB and right.state == STATE_HUB:
            rule = "1+1→1 枢上加枢"
        elif left.state == right.state:
            rule = f"{left.state}+{right.state}→{result} 同态相叠"
        else:
            rule = f"{left.state}+{right.state}→{result}{'*' if starred else ''} 枢参与偏态"
        return result, starred, rule
    # 表外组合：0+2 已列；其余表外（不应存在，防御性）入悬枢
    return STATE_HUB, True, "表外组合入悬枢 1*"


def encode_block(elements: list[Element]) -> BlockResult:
    """把语义元列表编码为一个块，按「枢优先结合」顺序耦合。

    - 块内有枢（态 1）：先结算枢与枢，得总枢；再由总枢与其余义元从左到右耦合。
    - 无枢：从左到右依次耦合。
    - 带 * 结果态按原态参与、按带枢记档。
    - 表外组合或不可闭合 → 悬枢 1*。
    """
    if not elements:
        return BlockResult(state=STATE_HUB, suspended=True,
                           hub_marks=["空块悬枢"], trace=["空块 → 1*（悬）"])

    steps: list[CouplingStep] = []
    hub_marks: list[str] = []
    trace: list[str] = []

    hubs = [e for e in elements if e.state == STATE_HUB]
    rest = [e for e in elements if e.state != STATE_HUB]

    if hubs:
        # 枢优先：先结算枢与枢
        if len(hubs) == 1:
            hub = hubs[0]
            trace.append(f"总枢＝{hub}")
        else:
            hub = hubs[0]
            trace.append(f"总枢起＝{hub}")
            for h in hubs[1:]:
                state, starred, rule = _couple_pair(hub, h)
                steps.append(CouplingStep(hub, h, state, starred, rule))
                if starred:
                    hub_marks.append(f"{hub.label}×{h.label} 带枢记档")
                hub = Element(f"{hub.label}·{h.label}", state)
                trace.append(f"枢枢耦合：{rule} → {hub}")
        # 总枢与其余义元从左到右
        current = hub
        for e in rest:
            state, starred, rule = _couple_pair(current, e)
            steps.append(CouplingStep(current, e, state, starred, rule))
            if starred:
                hub_marks.append(f"{current.label}×{e.label} 带枢记档")
            trace.append(f"枢义耦合：{current} ⊕ {e} → {rule}")
            current = Element(f"{current.label}·{e.label}", state)
        final = current
    else:
        # 无枢：从左到右
        current = elements[0]
        for e in elements[1:]:
            state, starred, rule = _couple_pair(current, e)
            steps.append(CouplingStep(current, e, state, starred, rule))
            if starred:
                hub_marks.append(f"{current.label}×{e.label} 带枢记档")
            trace.append(f"顺次耦合：{current} ⊕ {e} → {rule}")
            current = Element(f"{current.label}·{e.label}", state)
        final = current

    # 对冲归中（0+2 或 2+0）本身即闭合，不算表外悬枢；
    # 仅当无枢且终态归中、又非（直接或末步）对冲归中时，才入悬枢。
    last_step = steps[-1] if steps else None
    ended_in_duichong = (last_step is not None
                         and last_step.rule.startswith(("0+2→1", "2+0→1")))
    suspended = final.state == STATE_HUB and not hubs and not ended_in_duichong
    if suspended:
        trace.append("无枢而终态归中 → 表外，入悬枢 1*")

    return BlockResult(state=final.state, suspended=suspended,
                       steps=steps, hub_marks=hub_marks, trace=trace)

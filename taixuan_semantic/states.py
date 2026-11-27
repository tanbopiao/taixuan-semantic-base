"""三态基底：0 阴（敛）、1 中（枢）、2 阳（发），以及带星结果态。

依据《太玄语义转译基座 V1.0》法则一「三态基底」：
0 阴、1 中、2 阳；1 为转化门，非插值。
带星态（0*、2*）是枢参与耦合后保留枢属性的结果态，
按原态参与后续耦合、按带枢记档（法则五）。
"""

from __future__ import annotations

STATE_YIN = 0
STATE_HUB = 1
STATE_YANG = 2

VALID_STATES = (STATE_YIN, STATE_HUB, STATE_YANG)

STATE_NAMES = {
    0: "阴（敛）",
    1: "中（枢）",
    2: "阳（发）",
}


class StateError(ValueError):
    """非法状态值。"""


def validate(value: int) -> int:
    """校验一个语义元取值是否为合法三态。"""
    if isinstance(value, bool) or not isinstance(value, int):
        raise StateError(f"语义元取值必须是整数 0/1/2，得到 {value!r}")
    if value not in VALID_STATES:
        raise StateError(f"语义元取值超出三态范围：{value}（合法值 0阴/1枢/2阳）")
    return value


def name(value: int) -> str:
    """返回状态的中文名。"""
    validate(value)
    return STATE_NAMES[value]


class Element:
    """一个语义元：名＋态。

    态取 0（阴·敛）/1（中·枢）/2（阳·发）。
    """

    __slots__ = ("label", "state")

    def __init__(self, label: str, state: int):
        self.label = label
        self.state = validate(state)

    def __repr__(self) -> str:
        return f"Element({self.label!r}, {self.state})"

    def __str__(self) -> str:
        return f"{self.label}【{self.state}】"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Element):
            return NotImplemented
        return self.label == other.label and self.state == other.state

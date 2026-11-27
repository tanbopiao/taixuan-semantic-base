"""太玄语义转译基座：三态耦合裁决与五大转译模式。

纯标准库实现，Python >= 3.10。
九条法则、五大模式、回归语料均以《太玄语义转译基座 V1.0》为准。
"""

from .states import Element, StateError, STATE_YIN, STATE_HUB, STATE_YANG
from .couple import encode_block, BlockResult, RULES, SUSPENDED
from .patterns import PATTERNS, identify, describe
from .corpus import DAODEJING_CH1, HUB_ANCHORS, verify_corpus

__version__ = "0.1.0"

__all__ = [
    "Element", "StateError", "STATE_YIN", "STATE_HUB", "STATE_YANG",
    "encode_block", "BlockResult", "RULES", "SUSPENDED",
    "PATTERNS", "identify", "describe",
    "DAODEJING_CH1", "HUB_ANCHORS", "verify_corpus",
]

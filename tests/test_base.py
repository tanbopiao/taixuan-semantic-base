"""裁决表全路径 + 枢优先结合 + 道德经首章回归测试。

期望结果以试编码-道德经首章-v0.1.md 实测为准：
块1→1归、块2→1归、块3→0*归、块4→2归、块5→0*归、块6→2*归、块7→1归、块8→1归。
"""

import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from taixuan_semantic import (
    Element, StateError, encode_block, verify_corpus,
    DAODEJING_CH1, HUB_ANCHORS, RULES, SUSPENDED,
)

results = []


def check(name, ok):
    results.append((name, ok))
    print(f"  [{'PASS' if ok else 'FAIL'}] {name}")


print("=== 太玄语义转译基座 测试 ===")

# ---- 一、裁决表全路径（3x3 全组合）----
print("\n[一] 耦合裁决表全路径")
expectations = {
    (0, 0): (0, False),  # 同敛相叠
    (0, 1): (0, True),   # 1+0→0* 枢参与偏敛
    (0, 2): (1, False),  # 对冲归中
    (1, 0): (0, True),   # 1+0→0*
    (1, 1): (1, False),  # 枢上加枢
    (1, 2): (2, True),   # 1+2→2* 枢参与偏发
    (2, 0): (1, False),  # 对冲归中（对称）
    (2, 1): (2, True),   # 2+1→2*
    (2, 2): (2, False),  # 同发相叠
}
for (a, b), (exp_state, exp_star) in expectations.items():
    r = encode_block([Element("甲", a), Element("乙", b)])
    starred = bool(r.hub_marks)
    check(f"{a}+{b}→{r.state}{'*' if starred else ''}",
          r.state == exp_state and starred == exp_star and not r.suspended)

# 互化铁律：0↔2 必经 1（对冲归中即证）
check("互化铁律：0+2 与 2+0 均归中",
      encode_block([Element("甲", 0), Element("乙", 2)]).state == 1
      and encode_block([Element("甲", 2), Element("乙", 0)]).state == 1)

# ---- 二、枢优先结合顺序 ----
print("\n[二] 枢优先结合顺序")
# 多枢块：枢先结算，再与义元耦合
r = encode_block([Element("甲", 1), Element("乙", 1), Element("丙", 0), Element("丁", 2)])
# 枢枢耦合 1+1→1；总枢与 0 → 0*；0* 按原态(0)与 2 → 1
check("多枢块：枢先结算再顺次耦合，终态 1", r.state == 1 and not r.suspended)
check("多枢块带枢记档非空", len(r.hub_marks) >= 1)

# 无枢块从左到右
r2 = encode_block([Element("甲", 0), Element("乙", 0), Element("丙", 2)])
# 0+0→0；0+2→1
check("无枢块从左到右：0+0→0, 0+2→1", r2.state == 1 and not r2.suspended)

# ---- 三、悬枢路径 ----
print("\n[三] 悬枢路径")
r3 = encode_block([])
check("空块 → 悬枢", r3.suspended and r3.state == 1)

# ---- 四、非法输入 ----
print("\n[四] 非法输入")
try:
    Element("甲", 3)
    check("非法态 3 被拒", False)
except StateError:
    check("非法态 3 被拒", True)

# ---- 五、道德经首章八块回归 ----
print("\n[五] 道德经首章八块回归（期望以试编码文档为准）")
expected = [1, 1, 0, 2, 0, 2, 1, 1]
for i, block in enumerate(DAODEJING_CH1):
    r = encode_block(block.elements)
    starred = bool(r.hub_marks)
    exp_str = f"{expected[i]}{'*' if i in (2, 4, 5) else ''}"
    check(f"块{i+1}「{block.source}」→ {exp_str}（归）",
          r.state == expected[i] and not r.suspended)

# ---- 六、明枢锚清单 ----
print("\n[六] 明枢锚清单")
check(f"明枢锚 27 处立档（实际 {len(HUB_ANCHORS)}）", len(HUB_ANCHORS) == 27)

# ---- 七、verify_corpus 一致性 ----
print("\n[七] verify_corpus 一致性")
report = verify_corpus()
check(f"verify_corpus 报告 {report['passed']}/{report['total']} 闭合",
      report["passed"] == report["total"] == 8 and not report["failures"])

n_pass = sum(1 for _, ok in results if ok)
print(f"\n结论：{n_pass}/{len(results)} 过")
sys.exit(0 if n_pass == len(results) else 1)

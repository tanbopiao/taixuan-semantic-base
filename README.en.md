# taixuan-semantic-base (Taixuan Semantic Base)

[中文](README.md) | English

[![MCP server](https://glama.ai/mcp/servers/tanbopiao/taixuan-semantic-base/badges/score.svg)](https://glama.ai/mcp/servers/tanbopiao/taixuan-semantic-base)

A reusable base that encodes Chinese semantic chunks into three-valued symbols and adjudicates them through a fixed coupling table, with an MCP service shell attached. Pure standard library, Python >= 3.10.


## What this is

Taixuan semantic translation splits a semantic chunk into several **semantic elements**, each taking one of three states:

- **0 Yin (receptive)** — converging, hidden, not yet manifest
- **1 Zhong (pivot)** — transformation gate, hinge, neutral middle ground
- **2 Yang (expressive)** — manifesting, outward, generative

Elements within a chunk are coupled step by step through the **coupling adjudication table**, yielding the chunk's final state and a closure verdict (closed / suspended).

## Nine rules (rule layer, finalized)

1. **Three-valued base**: 0 Yin, 1 Zhong, 2 Yang; 1 is a transformation gate, not an interpolation.
2. **Meaning before symbol**: bind to senses, not to glyphs.
3. **Mutual-transformation iron rule**: 0↔2 must pass through 1; without a pivot, no transformation.
4. **Coupling adjudication table**: same states stack (0+0→0, 2+2→2, 1+1→1); opposition 0+2→1; with a pivot involved 1+0→0*, 1+2→2*; off-table results enter the suspended pivot 1*.
5. **Association order**: pivots bind first — if the chunk contains pivots, settle pivot-to-pivot first, then couple the chief pivot with the remaining elements left to right; without pivots, left to right; results marked * participate by their original state but are recorded as pivot-bearing.
6. **Split granularity**: minimal independent senses first; compound senses may be assigned a state as a whole or split and coupled — both routes must converge, otherwise the whole element enters the suspended pivot pending contextual locking.
7. **Weak auxiliary state tightening**: allowed only when the chief-state coupling cannot close under the adjudication table, and must be recorded in the pivot marks; weak auxiliary states must never overwrite the chief state.
8. **Hierarchical nesting**: structurally isomorphic, not used as evidence.
9. **Dissipation correspondence**: narrative at the connotation layer only, never a basis for verification.

## Five translation patterns (pattern layer)

Induced from high-frequency trial encodings of classical texts:

1. **Receptive operator**: the "not-X / without-X" construction = standard receptive operator, manifest state converges into hiding.
2. **Opposition-coexistence pivot figure**: "X yet not Y" = opposition coexistence, established through the pivot.
3. **Manifest self-exhaustion**: "what flourishes grows old" = the 2→0 manifest self-exhaustion law.
4. **Tracing back to the receptive**: "prior to X / ancestor of all things" = the 0→2 trace-back-to-source pattern.
5. **Gaining the pivot through receptivity**: "bearing the realm's stains / placing oneself behind" = the 0→1 receptive-to-pivot pattern.

## Installation (PyPI)

```bash
pip install taixuan-semantic-base
```

After installation you get the MCP service shell CLI entry `taixuan-semantic-base` (STDIO transport). Listed in the official MCP Registry: `io.github.tanbopiao/taixuan-semantic-base`. You can also run it from source (see below).

## Quick start

```python
from taixuan_semantic import Element, encode_block, verify_corpus

# Chapter 1 of the Dao De Jing, block 1: 道可道，非常道
result = encode_block([
    Element("道体", 1),      # pivot (Zhong)
    Element("可道", 2),      # Yang
    Element("非常道", 0),    # Yin
])
print(result.serialize())   # 1 (closed)
print(result.trace)         # coupling trace

# Run the regression corpus (eight blocks of Dao De Jing chapter 1)
report = verify_corpus()
print(f"closed: {report['passed']}/{report['total']}")
```

## MCP service shell (STDIO)

Configure in any MCP client (Claude Desktop, Cursor, etc.):

```json
{
  "mcpServers": {
    "taixuan-semantic-base": {
      "command": "python3",
      "args": ["/full/path/to/taixuan-semantic-base/taixuan_semantic/server.py"],
      "env": {"PYTHONPATH": "/full/path/to/taixuan-semantic-base"}
    }
  }
}
```

Five tools:

| Tool | Description |
|---|---|
| `base_rules` | Returns the nine translation rules |
| `couple` | Two-state coupling verdict |
| `encode_block` | List of semantic elements → chunk encoding and closure verdict |
| `patterns` | The five patterns (accepts a sentence for lexical recognition) |
| `verify_corpus` | Runs the regression corpus and reports the closure rate |

## Regression corpus

The regression baseline comes from block-by-block trial encoding of Dao De Jing chapter 1 (eight blocks) plus a 27-entry clear-pivot anchor list. Expected results follow the trial-encoding document: block1→1 closed, block2→1 closed, block3→0* closed, block4→2 closed, block5→0* closed, block6→2* closed, block7→1 closed, block8→1 closed.

## Running tests

```bash
python3 tests/test_base.py
```

Covers: all 3×3 adjudication-table paths, the mutual-transformation iron rule, pivot-first association order, the suspended-pivot path, invalid inputs, the eight-block Dao De Jing chapter 1 regression, the clear-pivot anchor list, and corpus-verification consistency.

## License

Dual-licensed: AGPL-3.0 (default) or a commercial license for closed-source use — see [DUAL-LICENSE.md](DUAL-LICENSE.md).

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（21 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智 AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by YUANSHU</sub></p>
<!-- PORTAL:END -->

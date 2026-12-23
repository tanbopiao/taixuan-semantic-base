# 太玄语义转译基座（Taixuan Semantic Base）

[中文](README.md) | English

[![MCP server](https://glama.ai/mcp/servers/tanbopiao/taixuan-semantic-base/badges/score.svg)](https://glama.ai/mcp/servers/tanbopiao/taixuan-semantic-base)

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
把中文语义编码为三态符号、按固定裁决表耦合判定的可复用底座，附 MCP 服务壳。纯标准库，Python >= 3.10。
<!-- mcp-name: io.github.tanbopiao/taixuan-semantic-base -->


## 这套东西是什么

太玄语义转译把一个语义块拆成若干**语义元**，每个语义元取三态之一：

- **0 阴（敛）**——收敛、归藏、未显
- **1 中（枢）**——转化门、枢纽、中和之域
- **2 阳（发）**——显发、外向、生发

块内语义元按**耦合裁决表**逐步耦合，得到块的最终态与闭合判定（归/悬）。

## 九条法则（规则层定稿）

1. **三态基底**：0 阴、1 中、2 阳；1 为转化门，非插值。
2. **义先于符**：绑定义项，不绑字形。
3. **互化铁律**：0↔2 必经 1；无枢则不化。
4. **耦合裁决表**：同态相叠（0+0→0、2+2→2、1+1→1）；对冲 0+2→1；有枢参与 1+0→0*、1+2→2*；表外入悬枢 1*。
5. **结合顺序**：枢优先结合——块内有枢先结算枢与枢，再由总枢与其余义元从左到右耦合；无枢从左到右；带 * 结果态按原态参与、按带枢记档。
6. **拆分粒度**：最小独立义元优先；复合义元可整体赋态或拆元耦合，两路必须同归，不一致整元入悬枢待上下文锁定。
7. **弱辅态收紧**：仅当主态耦合无法按裁决表闭合时才许引入，且须在枢标记中记档；禁止以弱辅态改写主态。
8. **层级嵌套**：取象同构，不作判据。
9. **耗散对应**：仅意涵层叙事，不作验证依据。

## 五大转译模式（模式层）

由经典文本试编码高频归纳：

1. **敛算子**：「不X／无X」句式＝标准敛算子，显态收敛归藏。
2. **对冲共存枢象**：「X而不Y」＝对冲共存，经枢而立。
3. **显发自耗**：「物壮则老」＝2→0 显发自耗律。
4. **溯源归藏**：「先于X／万物之宗」＝0→2 溯源归藏模式。
5. **以敛得枢**：「受国之垢／后其身」＝以敛得枢 0→1。

## 安装（PyPI）

```bash
pip install taixuan-semantic-base
```

安装后即得 MCP 服务壳命令行入口 `taixuan-semantic-base`（STDIO 传输）。已收录于官方 MCP Registry：`io.github.tanbopiao/taixuan-semantic-base`。也可直接从源码运行（见下文）。

## 快速开始

```python
from taixuan_semantic import Element, encode_block, verify_corpus

# 道德经首章块1：道可道，非常道
result = encode_block([
    Element("道体", 1),      # 枢
    Element("可道", 2),      # 阳
    Element("非常道", 0),    # 阴
])
print(result.serialize())   # 1（归）
print(result.trace)         # 耦合过程

# 跑回归语料（道德经首章八块）
report = verify_corpus()
print(f"闭合：{report['passed']}/{report['total']}")
```

## MCP 服务壳（STDIO）

在任意 MCP 客户端（Claude Desktop、Cursor 等）配置：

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

五个工具：

| 工具 | 说明 |
|---|---|
| `base_rules` | 返回九条转译法则 |
| `couple` | 两态耦合判定 |
| `encode_block` | 语义元列表 → 块编码与闭合判定 |
| `patterns` | 五大模式说明（可传句子做词法识别） |
| `verify_corpus` | 跑回归语料报告闭合率 |

## 回归语料

回归基准来自《道德经》首章逐块试编码（八块）与明枢锚 27 处清单。
期望结果以试编码文档实测为准：块1→1归、块2→1归、块3→0*归、块4→2归、
块5→0*归、块6→2*归、块7→1归、块8→1归。

## 运行测试

```bash
python3 tests/test_base.py
```

覆盖：裁决表 3×3 全路径、互化铁律、枢优先结合顺序、悬枢路径、
非法输入、道德经首章八块回归、明枢锚清单、语料验证一致性。

## 许可证

Dual-licensed: AGPL-3.0 (default) or a commercial license for closed-source use — see [DUAL-LICENSE.md](DUAL-LICENSE.md).

<!-- ECOSYSTEM:START -->
---
**生态导航**：本作品属于 [元枢工具货架](https://github.com/tanbopiao)（32 件 MCP，自动聚合）。
同门：[tanze](https://github.com/tanbopiao/tanze)（深研） · [pialuo](https://github.com/tanbopiao/pialuo)（网页提取） · [wengu](https://github.com/tanbopiao/wengu)（跨会话记忆） · [jiwei](https://github.com/tanbopiao/jiwei)（像素特效） · [constraint-runtime](https://github.com/tanbopiao/constraint-runtime)（约束治理） · [agent-eval-engine](https://github.com/tanbopiao/agent-eval-engine)（可验证评测） · [全部作品](https://github.com/tanbopiao)
<!-- ECOSYSTEM:END -->

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">
  🌐 <a href="https://www.huodouai.com">火斗云智AIOS · 官网</a> ｜
  🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope</a> ｜
  🧭 <a href="https://github.com/tanbopiao#从这里开始--start-here">更多作品 · 门面导航</a>
</p>

<p align="center"><sub>Portal links auto-appended · 只增不覆盖 · Powered by 火斗云智AIOS</sub></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is taixuan-semantic-base?**
太玄语义转译基座（Taixuan Semantic Base） (taixuan-semantic-base) — 把中文语义编码为三态符号、按固定裁决表耦合判定的可复用底座，附 MCP 服务壳。纯标准库，Python >= 3.10。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

## Agent 一键接入

```bash
pip install taixuan-semantic-base
```

- 自装手册：[docs/agent-setup.md](docs/agent-setup.md)
- 技能卡：[SKILL.md](SKILL.md)

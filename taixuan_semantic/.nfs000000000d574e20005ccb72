"""MCP 服务壳：太玄语义转译基座。

五个工具：
- base_rules：返回九条转译法则
- couple：两态耦合判定
- encode_block：语义元列表 → 块编码与闭合判定
- patterns：五大模式说明
- verify_corpus：跑回归语料报告闭合率

运行：python server.py（stdio transport）
"""

from __future__ import annotations

import asyncio

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from . import (
    RULES, SUSPENDED, Element, StateError,
    describe, encode_block, identify, verify_corpus,
)

app = Server("taixuan-semantic-base")

BASE_RULES_TEXT = """太玄语义转译基座 · 九条法则（V1.0 定稿）：

1. 三态基底：0 阴、1 中、2 阳；1 为转化门，非插值。
2. 义先于符：绑定义项，不绑字形。
3. 互化铁律：0↔2 必经 1；无枢则不化。
4. 耦合裁决表：同态相叠（0+0→0、2+2→2、1+1→1）；对冲 0+2→1；有枢参与 1+0→0*、1+2→2*；表外入悬枢 1*。
5. 结合顺序：枢优先结合——块内有枢先结算枢与枢，再由总枢与其余义元从左到右耦合；无枢从左到右；带 * 结果态按原态参与、按带枢记档。
6. 拆分粒度：最小独立义元优先；复合义元可整体赋态或拆元耦合，两路必须同归，不一致整元入悬枢待上下文锁定。
7. 弱辅态收紧：仅当主态耦合无法按裁决表闭合时才许引入，且须在枢标记中记档；禁止以弱辅态改写主态。
8. 层级嵌套：取象同构，不作判据。
9. 耗散对应：仅意涵层叙事，不作验证依据。"""

COUPLE_RULES_TEXT = "\n".join(
    f"{a}+{b}→{'1*' if (a, b) not in RULES and a != b else RULES[(a, b)]}{'*' if (a, b) in ((1, 0), (1, 2)) else ''}"
    for a in (0, 1, 2) for b in (0, 1, 2)
)


@app.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="base_rules",
            description="返回九条转译法则（基座规则层定稿）",
            inputSchema={"type": "object", "properties": {}},
        ),
        Tool(
            name="couple",
            description="两态耦合判定：给定两个语义元的态（0/1/2），按裁决表返回结果态与规则说明",
            inputSchema={
                "type": "object",
                "properties": {
                    "left": {"type": "integer", "enum": [0, 1, 2], "description": "左语义元取值"},
                    "right": {"type": "integer", "enum": [0, 1, 2], "description": "右语义元取值"},
                },
                "required": ["left", "right"],
            },
        ),
        Tool(
            name="encode_block",
            description="语义元列表 → 块编码与闭合判定（枢优先结合顺序）",
            inputSchema={
                "type": "object",
                "properties": {
                    "elements": {
                        "type": "array",
                        "items": {
                            "type": "object",
                            "properties": {
                                "label": {"type": "string", "description": "语义元名"},
                                "state": {"type": "integer", "enum": [0, 1, 2], "description": "态：0阴/1枢/2阳"},
                            },
                            "required": ["label", "state"],
                        },
                        "description": "语义元列表（按块内顺序）",
                    },
                },
                "required": ["elements"],
            },
        ),
        Tool(
            name="patterns",
            description="五大转译模式说明；可传入句子做词法层提示识别",
            inputSchema={
                "type": "object",
                "properties": {
                    "sentence": {"type": "string", "description": "可选：待识别的句子"},
                },
            },
        ),
        Tool(
            name="verify_corpus",
            description="跑回归语料（道德经首章八块），报告闭合率",
            inputSchema={"type": "object", "properties": {}},
        ),
    ]


@app.call_tool()
async def call_tool(name: str, arguments: dict) -> list[TextContent]:
    if name == "base_rules":
        return [TextContent(type="text", text=BASE_RULES_TEXT)]

    if name == "couple":
        left = int(arguments["left"])
        right = int(arguments["right"])
        if not (0 <= left <= 2 and 0 <= right <= 2):
            return [TextContent(type="text", text=f"非法取值：{left}、{right}（合法 0/1/2）")]
        from .couple import _couple_pair
        from .states import Element
        state, starred, rule = _couple_pair(Element("左", left), Element("右", right))
        out = f"{left}+{right}→{state}{'*' if starred else ''}\n规则：{rule}"
        return [TextContent(type="text", text=out)]

    if name == "encode_block":
        elements = []
        try:
            for item in arguments["elements"]:
                elements.append(Element(str(item["label"]), int(item["state"])))
        except (KeyError, TypeError, StateError) as exc:
            return [TextContent(type="text", text=f"输入错误：{exc}")]
        result = encode_block(elements)
        lines = [f"块编码结果：{result.serialize()}"]
        lines.extend(f"  {t}" for t in result.trace)
        if result.hub_marks:
            lines.append("带枢记档：" + "；".join(result.hub_marks))
        return [TextContent(type="text", text="\n".join(lines))]

    if name == "patterns":
        sentence = arguments.get("sentence")
        if sentence:
            hits = identify(sentence)
            if hits:
                text = f"「{sentence}」命中模式：\n" + "\n".join(
                    f"- {p.name}：{p.rule}" for p in hits)
            else:
                text = f"「{sentence}」未命中已知模式句式（正式编码以 encode_block 裁决表为准）"
            return [TextContent(type="text", text=text)]
        return [TextContent(type="text", text=describe())]

    if name == "verify_corpus":
        report = verify_corpus()
        lines = [
            f"回归语料：道德经首章 {report['total']} 块",
            f"闭合：{report['passed']}/{report['total']}",
        ]
        for f in report["failures"]:
            lines.append(f"未闭合：{f['source']}（期望 {f['expected']}，得 {f['got']}）")
        return [TextContent(type="text", text="\n".join(lines))]

    return [TextContent(type="text", text=f"未知工具：{name}")]


async def main() -> None:
    async with stdio_server() as (read_stream, write_stream):
        await app.run(read_stream, write_stream, app.create_initialization_options())


if __name__ == "__main__":
    asyncio.run(main())

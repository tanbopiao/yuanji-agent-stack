# YUANJI Agent Stack 治理内核 · yuanji-agent-stack

> 铭文：元机执枢，治理有栈

## 逻辑本体

治理内核栈：从宗源内核蒸馏而来的治理层——身份、纪律、状态三层先行，栈不成不对外服务。

## 架构

```
src/yuanji_agent_stack/core.py   # 核心算子
mcp_server.py # MCP stdio 服务入口
tests/test_core.py
```

## 算子注册

- `yuanji.compose.v1`

## 用法

```
python3 mcp_server.py（stdio）
```

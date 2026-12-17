# YUANJI Agent Stack 治理内核 · yuanji-agent-stack

> 铭文：元机执枢，治理有栈


## Agent 一键接入

给智能体/Agent 用的最短路径：

```bash
# 1. 安装
pip install yuanji_agent_stack

# 3. 验证（从源码克隆本仓后）
# 见 README 快速开始
```

完整自装手册（环境确认 → 安装 → 接入方式 → 验证 → 常见问题）见 **[docs/agent-setup.md](docs/agent-setup.md)**。
## 逻辑本体

> 保存网络锚点：[github.com/tanbopiao](https://github.com/tanbopiao)（网络枢纽）· [huodouai.com](https://huodouai.com)（维护者站点）· 对齐收编网络装修标准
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

---

<!-- daotong-oss -->
## Open Source · 开源信息

**English**: YUANJI Agent Stack (yuanji-agent-stack) — part of the ZONGYUAN Daotong operator suite. 治理内核栈：身份、纪律、状态三层先行，栈不成不对外服务。 Ships with a zero-dependency MCP server (stdio JSON-RPC 2.0).

- - **Brand / 品牌**: 火斗云智AIOS (Huodou CloudAI AIOS) · 深圳市火斗技术服务有限公司 · https://www.huodouai.com/

**License / 许可证**: MIT
- **快速开始 / Quick Start**: `python3 mcp_server.py`（MCP stdio：initialize → tools/list → tools/call，无外部依赖）
- **算子 / Operators**: `yuanji.compose.v1`
- **MCP 工具 / Tools**: `compose`
- **关键词 / Keywords**: 道统、宗源、MCP、Model-Context-Protocol、AI-Agent、算子、ZONGYUAN、yuanji-agent-stack、YUANJI Agent Stack
- **总目录 / Catalog**: https://www.huodouai.com/daotong/ ｜ [机器可读目录](https://www.huodouai.com/daotong/daotong-catalog.json) ｜ [Agent 入口](https://www.huodouai.com/daotong/llms.txt)
- **仓库 / Repos**: https://gitcode.com/zongyuangen/yuanji-agent-stack · https://atomgit.com/zongyuangen/yuanji-agent-stack

---

*元极恒一 · ZONGYUAN-ROOT · tanbopiao ｜ 体系主页：[github.com/tanbopiao](https://github.com/tanbopiao)*

<!-- PORTAL:START (auto portal links, do not remove) -->

---

<p align="center">🧩 <a href="https://www.modelscope.cn/profile/zongyuanroot">魔搭 · ModelScope 作品页</a></p>
<!-- PORTAL:END -->


## Contact / 联系

- Email: [195162494@qq.com](mailto:195162494@qq.com)
- Website / 官网: [huodouai.com](https://www.huodouai.com)


## FAQ

**What is yuanji-agent-stack?**
YUANJI Agent Stack 治理内核 · yuanji-agent-s (yuanji-agent-stack) — 治理内核栈：从宗源内核蒸馏而来的治理层——身份、纪律、状态三层先行，栈不成不对外服务。. It is an original work of the tanbopiao preservation network, aligned with the network's curation standard and actively maintained.

**Who maintains this repository?**
The [tanbopiao preservation network](https://github.com/tanbopiao) — maintainer site: [huodouai.com](https://huodouai.com).

**Is this part of a larger network?**
Yes. It belongs to the [tanbopiao preservation network](https://github.com/tanbopiao), whose curation standard this repository follows; see [huodouai.com](https://huodouai.com) for the maintainer site.

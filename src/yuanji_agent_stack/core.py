"""元机治理栈：组装算子。"""
from __future__ import annotations
from typing import Any, Dict, List

MIN_LAYERS = ["identity", "discipline", "state"]


def compose(layers: Dict[str, Any]) -> Dict[str, Any]:
    """治理栈组装：三层齐备方可对外。"""
    missing = [l for l in MIN_LAYERS if l not in layers]
    return {"serving": not missing, "missing": missing}


DISPATCH = {"compose": compose}
TOOLS_META = {"compose": {"desc": "治理栈组装校验", "schema": {"type": "object", "properties": {"layers": {"type": "object"}}, "required": ["layers"]}}}

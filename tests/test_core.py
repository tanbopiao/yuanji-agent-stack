import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from yuanji_agent_stack.core import compose, MIN_LAYERS


def test_stack_serving():
    assert compose({l: 1 for l in MIN_LAYERS})["serving"]


def test_incomplete_stack_not_serving():
    assert not compose({"identity": 1})["serving"]

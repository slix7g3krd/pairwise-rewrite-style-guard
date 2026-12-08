import pytest
import ai.rewrite as mod

CASES = [
    ("rwg_entity_keep", (1,)),
    ("rwg_fact_assert", (1,)),
    ("rwg_budget_limit", (1,)),
    ("rwg_unit_lock", (1,)),
    ("rwg_paragraph_map", (1,)),
    ("rwg_sentence_diff", (1,)),
    ("load_rewrite", (1,)),
    ("build_rewrite", (1,)),
    ("render_rewrite", (1,)),
    ("validate_rewrite", (1,)),
    ("metrics_rewrite", (1,)),
    ("audit_rewrite", (1,)),
    ("fallback_rewrite", (1,)),
    ("determinism_rewrite", (1,)),
    ("replay_rewrite", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None

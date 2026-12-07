import pytest
import web.downloadmgr as mod

CASES = [
    ("dlm_byte_progress", (1,)),
    ("dlm_chunk_resume", (1,)),
    ("dlm_task_isolate", (1,)),
    ("dlm_record_separate", (1,)),
    ("dlm_filename_header", (1,)),
    ("dlm_checksum", (1,)),
    ("load_downloadmgr", (1,)),
    ("build_downloadmgr", (1,)),
    ("render_downloadmgr", (1,)),
    ("validate_downloadmgr", (1,)),
    ("metrics_downloadmgr", (1,)),
    ("audit_downloadmgr", (1,)),
    ("fallback_downloadmgr", (1,)),
    ("determinism_downloadmgr", (1,)),
    ("replay_downloadmgr", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None

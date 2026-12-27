from attack_harness import logger as logger_module


def test_attack_logger_creates_unique_run_files(tmp_path, monkeypatch):
    monkeypatch.setattr(logger_module, "LOG_DIR", str(tmp_path))

    first = logger_module.AttackLogger()
    second = logger_module.AttackLogger()

    assert first.run_id != second.run_id
    assert first.log_file != second.log_file

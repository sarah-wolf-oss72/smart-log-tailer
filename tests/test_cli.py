from log_tailer.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_761f6e():
    raw = [" ledger ", "beacon\n", "  ", "delta"]
    assert process_data(raw) == ["ledger", "beacon", "delta"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == "|"
    assert run_diagnostic(verbose=False) == 0

from hash_verifier.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_b84c17():
    raw = [" alpha ", "cache\n", "  ", "vertex"]
    assert process_data(raw) == ["alpha", "cache", "vertex"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ","
    assert run_diagnostic(verbose=False) == 0

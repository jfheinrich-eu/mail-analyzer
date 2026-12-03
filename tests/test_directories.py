from mail_analyzer.config import (
    DATA_DIR,
    LOG_DIR,
    REPORT_DIR,
    ensure_app_directories,
)


def test_directories_exist():

    ensure_app_directories()

    assert DATA_DIR.exists()
    assert LOG_DIR.exists()
    assert REPORT_DIR.exists()

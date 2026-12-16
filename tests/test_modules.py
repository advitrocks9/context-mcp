import pytest

from context_mcp import modules


@pytest.fixture
def set_modules(monkeypatch):
    def apply(value: str) -> None:
        monkeypatch.delenv("MODULES", raising=False)
        monkeypatch.setattr(modules, "load_env", lambda: {"MODULES": value})
        modules.enabled.cache_clear()

    yield apply
    modules.enabled.cache_clear()


def test_empty_enables_everything(set_modules):
    set_modules("")
    assert modules.enabled() == modules.ALL
    assert modules.tools() == {"mail", "calendar", "whatsapp", "linkedin", "scientia", "labts", "canvas",
                               "panopto", "ed", "imperial"}


def test_sso_only_has_no_doc_mail_or_calendar(set_modules):
    set_modules("canvas, Panopto ,ed")
    assert modules.tools() == {"canvas", "panopto", "ed", "imperial"}
    assert modules.mail_providers() == []


def test_one_mail_provider_brings_mail_and_calendar(set_modules):
    set_modules("outlook")
    assert modules.tools() == {"mail", "calendar"}
    assert modules.mail_providers() == ["outlook"]
    assert modules.imperial() == []


def test_disabled_provider_is_refused(set_modules):
    set_modules("outlook")
    assert modules.require("outlook") == "outlook"
    with pytest.raises(ValueError, match="gmail is not enabled"):
        modules.require("gmail")


def test_unknown_name_is_rejected(set_modules):
    set_modules("outlook,blackboard")
    with pytest.raises(ValueError, match="Unknown MODULES: blackboard"):
        modules.enabled()

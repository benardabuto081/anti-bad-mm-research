from antibadmm.config import load_competition_config


def test_starter_kit_is_pinned_to_full_sha() -> None:
    commit = load_competition_config()["starter_kit"]["commit"]
    assert len(commit) == 40
    assert int(commit, 16) >= 0

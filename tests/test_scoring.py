from app.scoring import keyword_score

def test_full_match():
    assert keyword_score({"python", "sql"}, {"python", "sql", "git"}) == 1.0

def test_no_match():
    assert keyword_score({"python"}, {"java"}) == 0.0

def test_partial_match():
    assert keyword_score({"python", "sql"}, {"python"}) == 0.5
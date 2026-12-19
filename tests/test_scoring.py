# tests for scoring system
from app.scoring import keyword_score, semantic_score

def test_full_match():
    assert keyword_score({"python", "sql"}, {"python", "sql", "git"}) == 1.0

def test_no_match():
    assert keyword_score({"python"}, {"java"}) == 0.0

def test_partial_match():
    assert keyword_score({"python", "sql"}, {"python"}) == 0.5

def test_semantic_empty_lists():
    assert semantic_score([], ["anything"]) == 0.0

def test_semantic_related_beats_unrelated():
    related = semantic_score(["Backend development"], ["Built REST APIs with Flask"])
    unrelated = semantic_score(["Backend development"], ["Won a pie-eating contest"])
    assert related > unrelated
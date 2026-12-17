from app.extract import extract_skills

def test_finds_python():
    assert "python" in extract_skills("I use Python daily")

def test_java_not_matched_inside_javascript():
    assert "java" not in extract_skills("I know JavaScript")

def test_finds_cpp():
    assert "c++" in extract_skills("experience with C++")

def test_c_not_matched_inside_cpp():
    assert "c" not in extract_skills("experience with C++")

def test_alias_maps_to_canonical():
    assert "postgresql" in extract_skills("I use Postgres")
    assert "postgres" not in extract_skills("I use Postgres")
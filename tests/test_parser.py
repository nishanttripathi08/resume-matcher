from app.parser import split_lines

def test_split_lines_strips_bullets_and_drops_short_lines():
    text = "• Built REST APIs with Flask\nEducation\n- Python"
    assert split_lines(text) == ["Built REST APIs with Flask"]
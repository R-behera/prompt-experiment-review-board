from src.app.main import app


def test_title():
    assert app.title == 'Prompt Experiment Review Board'

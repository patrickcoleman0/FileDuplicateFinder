from filedupfind.core import find_duplicates

def test_smoke_import():
    assert callable(find_duplicates)

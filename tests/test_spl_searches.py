import os

def test_savedsearches_exist():
    path = "default/savedsearches.conf"
    assert os.path.exists(path), "savedsearches.conf bulunamadı!"

def test_spl_syntax_minimal():
    with open("default/savedsearches.conf") as f:
        content = f.read()
        assert "search =" in content, "Search satırı eksik!"

import os

def test_lookup_files():
    for file in os.listdir("lookups"):
        assert file.endswith(".csv"), "Lookup dosyası CSV değil!"

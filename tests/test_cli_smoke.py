import runpy

def test_cli_importable():
    mod = runpy.run_module("filedupfind.cli", run_name="__test__")
    assert "__name__" in mod

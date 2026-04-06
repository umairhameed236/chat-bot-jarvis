from jarvis import gui_app


def test_gui_module_exports_main():
    assert callable(gui_app.main)
    assert hasattr(gui_app, "JarvisDesktopApp")

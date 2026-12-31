"""Regression tests for saving YAML configurations."""
import os
import tempfile
import unittest
from pathlib import Path

from src.utils.config import ConfigManager


class TestConfigManagerSave(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        previous = Path.cwd()
        os.chdir(self.tmp.name)
        self.addCleanup(os.chdir, previous)
        Path("source.yaml").write_text("logging:\n  level: INFO\n", encoding="utf-8")

    def test_save_to_filename_in_current_directory(self):
        manager = ConfigManager("source.yaml")
        manager.set("logging.level", "DEBUG")
        manager.save("output.yaml")
        self.assertEqual(ConfigManager("output.yaml").get("logging.level"), "DEBUG")
        self.assertEqual(ConfigManager("source.yaml").get("logging.level"), "INFO")

    def test_save_to_original_bare_filename(self):
        manager = ConfigManager("source.yaml")
        manager.set("logging.level", "WARNING")
        manager.save()
        self.assertEqual(ConfigManager("source.yaml").get("logging.level"), "WARNING")

    def test_save_creates_nested_directories(self):
        manager = ConfigManager("source.yaml")
        manager.set("logging.level", "ERROR")
        target = Path("nested") / "settings" / "config.yaml"
        manager.save(str(target))
        self.assertEqual(ConfigManager(str(target)).to_dict(), manager.to_dict())

    def test_save_accepts_absolute_path(self):
        manager = ConfigManager("source.yaml")
        manager.set("logging.level", "WARNING")
        target = Path(self.tmp.name) / "absolute" / "config.yaml"
        manager.save(str(target))
        self.assertEqual(ConfigManager(str(target)).to_dict(), manager.to_dict())


if __name__ == "__main__":
    unittest.main()

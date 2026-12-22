import tempfile
import unittest
from pathlib import Path

from file_organizer import category_for, organize, unique_destination


class FileOrganizerTests(unittest.TestCase):
    def test_category_is_case_insensitive(self):
        self.assertEqual(category_for(Path("photo.JPG")), "Images")

    def test_unknown_extension_uses_other(self):
        self.assertEqual(category_for(Path("notes.xyz")), "Other")

    def test_unique_destination_avoids_overwrite(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            (folder / "report.txt").write_text("existing", encoding="utf-8")
            result = unique_destination(folder / "report.txt")
            self.assertEqual(result.name, "report_1.txt")

    def test_preview_does_not_move_files(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            sample = folder / "photo.jpg"
            sample.write_text("sample", encoding="utf-8")

            count = organize(folder)

            self.assertEqual(count, 1)
            self.assertTrue(sample.exists())
            self.assertFalse((folder / "Images").exists())

    def test_apply_moves_files_into_category(self):
        with tempfile.TemporaryDirectory() as temp_dir:
            folder = Path(temp_dir)
            sample = folder / "photo.jpg"
            sample.write_text("sample", encoding="utf-8")

            count = organize(folder, apply_changes=True)

            self.assertEqual(count, 1)
            self.assertFalse(sample.exists())
            self.assertTrue((folder / "Images" / "photo.jpg").exists())


if __name__ == "__main__":
    unittest.main()

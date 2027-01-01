import os
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from flac2mp3.main import main


class DirectoryOutputTests(unittest.TestCase):
    @patch("flac2mp3.main.check_ffmpeg_installed")
    @patch("flac2mp3.main.alive_bar")
    def test_default_output_is_sibling(self, bar, check_ffmpeg):
        for suffix in ("", os.sep, os.sep + "."):
            with self.subTest(suffix=suffix), TemporaryDirectory(dir=".") as root:
                album = Path(root) / "Album"
                album.mkdir()
                notes = album / "notes.txt"
                notes.write_bytes(b"track list")

                with patch.object(sys, "argv", ["flac2mp3", str(album) + suffix]):
                    main()

                self.assertEqual(list(album.iterdir()), [notes])
                copied = Path(root) / "Album_converted" / "notes.txt"
                self.assertEqual(copied.read_bytes(), b"track list")

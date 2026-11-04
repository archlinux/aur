import importlib.machinery
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

loader = importlib.machinery.SourceFileLoader(
    'launcher', str(Path(__file__).with_name('chatgpt-desktop')))
spec = importlib.util.spec_from_loader(loader.name, loader)
launcher = importlib.util.module_from_spec(spec)
loader.exec_module(launcher)


class LaunchSafety(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix='chatgpt-launch-test-')
        self.addCleanup(temporary.cleanup)
        self.tmp = Path(temporary.name)
        self.root = self.tmp / 'state'
        self.bundled = self.tmp / 'bundled'
        self.make_release(self.bundled, 42)
        for name, value in [('ROOT', self.root), ('BUNDLED', self.bundled)]:
            setting = patch.object(launcher, name, value)
            setting.start()
            self.addCleanup(setting.stop)

    def make_release(self, path, status):
        executable = path / launcher.EXE
        executable.parent.mkdir(parents=True)
        executable.write_text(f'#!/bin/sh\nexit {status}\n')
        executable.chmod(0o755)

    def test_first_launch_needs_neither_state_directory_nor_authorization(self):
        self.assertEqual(launcher.main(), 42)
        self.assertFalse(self.root.exists())

    def test_system_state_is_read_only_for_the_desktop_user(self):
        self.root.mkdir()
        lock = self.root / '.update.lock'
        lock.touch(mode=0o444)
        (self.root / 'current').symlink_to(self.bundled)
        self.root.chmod(0o555)
        self.addCleanup(self.root.chmod, 0o755)
        self.assertEqual(launcher.main(), 42)
        self.assertEqual(lock.stat().st_mode & 0o777, 0o444)

    def test_updated_release_takes_precedence_over_bundled_release(self):
        updated = self.tmp / 'updated'
        self.make_release(updated, 43)
        self.root.mkdir()
        (self.root / '.update.lock').touch()
        (self.root / 'current').symlink_to(updated)
        self.assertEqual(launcher.main(), 43)

    def test_missing_current_release_still_opens_the_packaged_release(self):
        self.root.mkdir()
        (self.root / '.update.lock').touch()
        (self.root / 'current').symlink_to(self.root / 'missing')
        self.assertEqual(launcher.main(), 42)

    def test_arguments_are_forwarded(self):
        script = self.bundled / launcher.EXE
        script.write_text('#!/bin/sh\n[ "$1" = "codex://new" ]\n')
        script.chmod(0o755)
        with patch.object(launcher.sys, 'argv', ['chatgpt-desktop', 'codex://new']):
            self.assertEqual(launcher.main(), 0)

    def test_root_is_refused(self):
        with patch.object(launcher.os, 'geteuid', return_value=0):
            with self.assertRaises(SystemExit):
                launcher.main()


if __name__ == '__main__':
    unittest.main()

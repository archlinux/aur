import importlib.machinery
import importlib.util
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch

loader = importlib.machinery.SourceFileLoader(
    'updater', str(Path(__file__).with_name('antigravity-update'))
)
spec = importlib.util.spec_from_loader(loader.name, loader)
updater = importlib.util.module_from_spec(spec)
loader.exec_module(updater)


class FakeResponse(io.BytesIO):
    def __init__(self, data, content_length=None):
        super().__init__(data)
        self.headers = {}
        if content_length is not None:
            self.headers['Content-Length'] = str(content_length)


def page_html(release_id):
    return (
        f'<a href="https://storage.googleapis.com/antigravity-public/'
        f'antigravity-hub/{release_id}/linux-x64/Antigravity.tar.gz">Linux</a>'
    ).encode()


class UpdateSafety(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(prefix='antigravity-update-test-')
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.proc = self.root / 'proc'
        self.proc.mkdir()
        # Keep real process entries only when a test explicitly adds them.
        # Unrelated host PIDs may disappear and legitimately defer collection.
        paths = patch.object(
            updater, 'Path',
            side_effect=lambda value: self.proc if str(value) == '/proc' else Path(value),
        )
        paths.start()
        self.addCleanup(paths.stop)
        self.previous_id = '2.36.0-1000000000000001'
        self.next_id = '2.41.2-6477684595884032'
        self.previous = self.root / ('release-' + self.previous_id)
        self.previous.mkdir()
        (self.root / 'current').symlink_to(self.previous.name)
        self.root_patch = patch.object(updater, 'ROOT', self.root)
        self.root_patch.start()
        self.addCleanup(self.root_patch.stop)
        self.argv_patch = patch.object(sys, 'argv', ['antigravity-update'])
        self.argv_patch.start()
        self.addCleanup(self.argv_patch.stop)

    def attempt(self, archive, content_length=None):
        with patch.object(updater, 'fetch', side_effect=[
            FakeResponse(page_html(self.next_id)),
            FakeResponse(archive, content_length=content_length),
        ]):
            updater.main()

    def assert_previous_preserved(self):
        self.assertEqual((self.root / 'current').resolve(), self.previous)
        self.assertTrue(self.previous.is_dir())
        self.assertFalse(list(self.root.glob('.update-*')))
        self.assertFalse((self.root / ('release-' + self.next_id)).exists())

    def test_abandoned_downloads_are_removed_without_following_symlinks(self):
        abandoned = self.root / '.update-interrupted'
        abandoned.mkdir()
        (abandoned / 'Antigravity.tar.gz').write_bytes(b'partial download')
        with tempfile.TemporaryDirectory(prefix='antigravity-outside-') as outside:
            protected = Path(outside) / 'keep'
            protected.write_bytes(b'not updater data')
            link = self.root / '.update-link'
            link.symlink_to(outside)
            with patch.object(updater, 'fetch', return_value=FakeResponse(page_html(self.previous_id))):
                updater.main()
            self.assertFalse(abandoned.exists())
            self.assertFalse(link.is_symlink())
            self.assertEqual(protected.read_bytes(), b'not updater data')
        self.assertEqual((self.root / 'current').resolve(), self.previous)

    def test_packaged_release_is_not_downloaded_again(self):
        with tempfile.TemporaryDirectory(prefix='antigravity-bundled-') as bundled:
            release = Path(bundled) / self.previous.name
            release.mkdir()
            (self.root / 'current').unlink()
            (self.root / 'current').symlink_to(release)
            with patch.object(updater, 'fetch', side_effect=[
                FakeResponse(page_html(self.previous_id)),
                AssertionError('Packaged release must not be downloaded again'),
            ]):
                updater.main()
            self.assertEqual((self.root / 'current').resolve(), release)
            self.assertTrue(release.is_dir())

    def test_verified_release_replaces_current_and_removes_unused_previous(self):
        archive = io.BytesIO()
        with tarfile.open(fileobj=archive, mode='w:gz') as bundle:
            for name, data, mode in [
                ('antigravity', b'#!/bin/sh\nexit 0\n', 0o755),
                ('resources/app.asar', b'asar-payload', 0o644),
            ]:
                member = tarfile.TarInfo('Antigravity-x64/' + name)
                member.mode = mode
                member.size = len(data)
                bundle.addfile(member, io.BytesIO(data))
        data = archive.getvalue()
        self.attempt(data, content_length=len(data))
        installed = self.root / ('release-' + self.next_id)
        self.assertEqual((self.root / 'current').resolve(), installed)
        self.assertTrue((installed / 'resources/app.asar').is_file())
        self.assertFalse(self.previous.exists())
        self.assertFalse(list(self.root.glob('.update-*')))

    def test_truncated_download_preserves_current_release(self):
        with self.assertRaisesRegex(ValueError, 'size mismatch'):
            self.attempt(b'short', content_length=999)
        self.assert_previous_preserved()

    def test_archive_cannot_escape_extraction_directory(self):
        archive = io.BytesIO()
        with tarfile.open(fileobj=archive, mode='w:gz') as bundle:
            member = tarfile.TarInfo('../../escaped')
            member.size = 6
            bundle.addfile(member, io.BytesIO(b'escape'))
        data = archive.getvalue()
        with self.assertRaises(tarfile.FilterError):
            self.attempt(data, content_length=len(data))
        self.assert_previous_preserved()
        self.assertFalse((self.root / 'escaped').exists())

    def test_invalid_download_page_preserves_current_release(self):
        with patch.object(updater, 'fetch', return_value=FakeResponse(b'no links here')):
            with self.assertRaisesRegex(ValueError, 'Expected 1 linux-x64'):
                updater.main()
        self.assert_previous_preserved()

    def test_inconclusive_process_snapshot_does_not_delete_releases(self):
        old = self.root / 'release-2.35.0-1000000000000000'
        old.mkdir()
        proc = self.root / 'proc'
        (proc / '123').mkdir(parents=True)
        with patch.object(updater, 'Path', return_value=proc):
            updater.prune(self.root)
        self.assertTrue(old.is_dir())
        self.assertEqual((self.root / 'current').resolve(), self.previous)

    def test_non_app_daemon_does_not_prevent_release_cleanup(self):
        old = self.root / 'release-2.35.0-1000000000000000'
        old.mkdir()
        proc = self.root / 'proc'
        daemon = proc / '123'
        daemon.mkdir(parents=True)
        (daemon / 'comm').write_text('gpg-agent\n')
        with patch.object(updater, 'Path', return_value=proc):
            updater.prune(self.root)
        self.assertFalse(old.exists())
        self.assertEqual((self.root / 'current').resolve(), self.previous)

    def test_old_release_survives_until_running_process_exits(self):
        active = self.root / 'release-2.35.0-1000000000000000'
        (active / 'resources/bin').mkdir(parents=True)
        shutil.copy2('/usr/bin/sleep', active / 'resources/bin/language_server')
        process = subprocess.Popen([str(active / 'resources/bin/language_server'), '60'])
        try:
            (self.proc / str(process.pid)).symlink_to(Path('/proc') / str(process.pid))
            with patch.object(updater.os, 'getuid', return_value=process.pid + 100000):
                updater.prune(self.root)
            self.assertTrue(active.is_dir())
        finally:
            process.terminate()
            process.wait(timeout=5)
            (self.proc / str(process.pid)).unlink(missing_ok=True)
        updater.prune(self.root)
        self.assertFalse(active.exists())
        self.assertEqual((self.root / 'current').resolve(), self.previous)


if __name__ == '__main__':
    unittest.main()

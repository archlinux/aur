import hashlib
import importlib.machinery
import importlib.util
import io
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch

HERE = Path(__file__).parent
loader = importlib.machinery.SourceFileLoader('chatgpt_update', str(HERE / 'chatgpt-desktop-update'))
spec = importlib.util.spec_from_loader(loader.name, loader)
updater = importlib.util.module_from_spec(spec)
loader.exec_module(updater)


def deb_archive(executable, tamper=None, escape=False):
    tar_stream = io.BytesIO()
    with tarfile.open(fileobj=tar_stream, mode='w:xz') as data:
        info = tarfile.TarInfo('./usr/lib/chatgpt/ChatGPT')
        info.mode = 0o755
        info.size = len(executable)
        data.addfile(info, io.BytesIO(executable))
        if escape:
            evil = tarfile.TarInfo('../escape')
            evil.size = 1
            data.addfile(evil, io.BytesIO(b'x'))
    data_bytes = tar_stream.getvalue()
    members = [(b'debian-binary', b'2.0\n'), (b'control.tar.xz', b''),
               (b'data.tar.xz', data_bytes)]
    archive = bytearray(b'!<arch>\n')
    for name, payload in members:
        if tamper:
            payload = tamper(payload)
        archive += (f'{name.decode():<16}{0:<12}{0:<6}{0:<6}{"100644":<8}'
                    f'{len(payload):<10}`\n').encode()
        archive += payload + b'\n' * (len(payload) & 1)
    return bytes(archive)


class Repository:
    """In-memory apt repository served through the updater's urlopen."""

    def __init__(self, key_home, key_id):
        self.key_home = key_home
        self.key_id = key_id
        self.files = {}
        self.requests = []

    def signature(self, body):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'body'
            signed = Path(directory) / 'InRelease'
            source.write_bytes(body)
            subprocess.run(
                ['gpg', '--homedir', str(self.key_home), '--batch', '--yes',
                 '--local-user', self.key_id, '--digest-algo', 'SHA256',
                 '--output', str(signed), '--clearsign', str(source)],
                check=True, capture_output=True,
            )
            return signed.read_bytes()

    def publish(self, versions, escape=False, expiry='Tue, 01 Jan 2030 00:00:00 UTC'):
        packages = b''
        for version, executable in versions:
            digest = hashlib.sha256(deb_archive(executable, escape=escape)).hexdigest()
            path = f'pool/main/c/chatgpt/chatgpt_{version}_amd64.deb'
            payload = deb_archive(executable, escape=escape)
            self.files[path] = payload
            packages += (
                'Package: chatgpt\n'
                f'Version: {version}\n'
                'Architecture: amd64\n'
                f'Filename: {path}\n'
                f'Size: {len(payload)}\n'
                f'SHA256: {digest}\n'
                '\n'
            ).encode()
        self.files['dists/stable/main/binary-amd64/Packages'] = packages
        body = (
            'Origin: OpenAI\n'
            'Suite: stable\n'
            f'Date: Mon, 01 Jan 2029 00:00:00 UTC\n'
            f'Valid-Until: {expiry}\n'
            'SHA256:\n'
            f' {hashlib.sha256(packages).hexdigest()} {len(packages)} '
            'main/binary-amd64/Packages\n'
        ).encode()
        self.files['dists/stable/InRelease'] = self.signature(body)

    def urlopen(self, request, timeout=None):
        url = request.full_url
        self.requests.append(url)
        prefix = f'{updater.REPO}/'
        if not url.startswith(prefix):
            raise AssertionError(f'Unexpected URL {url}')
        path = url[len(prefix):]
        if path not in self.files:
            raise FileNotFoundError(url)
        return Response(self.files[path], url)


class Response(io.BytesIO):
    def __init__(self, data, url):
        super().__init__(data)
        self.url = url


class UpdateSafety(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.key_home = tempfile.mkdtemp(prefix='chatgpt-gpg-')
        cls.other_home = tempfile.mkdtemp(prefix='chatgpt-gpg-other-')
        for home, identity in ((cls.key_home, 'Repository <repo@example.com>'),
                               (cls.other_home, 'Other <other@example.com>')):
            subprocess.run(
                ['gpg', '--homedir', home, '--batch', '--passphrase', '',
                 '--quick-generate-key', identity, 'ed25519', 'sign', 'never'],
                check=True, capture_output=True,
            )
        cls.fingerprint = cls.fingerprint_of(cls.key_home)
        cls.other_fingerprint = cls.fingerprint_of(cls.other_home)

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(cls.key_home)
        shutil.rmtree(cls.other_home)

    @staticmethod
    def fingerprint_of(home):
        output = subprocess.run(
            ['gpg', '--homedir', home, '--batch', '--with-colons', '--fingerprint'],
            check=True, capture_output=True, text=True,
        ).stdout
        return [line.split(':')[9] for line in output.splitlines()
                if line.startswith('fpr:')][0]

    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix='chatgpt-update-test-')
        self.addCleanup(temporary.cleanup)
        self.tmp = Path(temporary.name)
        self.root = self.tmp / 'state'
        self.root.mkdir()
        self.keyring = self.tmp / 'repository.gpg'
        exported = subprocess.run(
            ['gpg', '--homedir', self.key_home, '--batch', '--export'],
            check=True, capture_output=True,
        ).stdout
        self.keyring.write_bytes(exported)
        self.repository = Repository(self.key_home, 'repo@example.com')
        for target, value in [('FINGERPRINT', self.fingerprint),
                              ('urlopen', lambda url, timeout=None:
                               self.repository.urlopen(url, timeout))]:
            setting = patch.object(updater, target, value)
            setting.start()
            self.addCleanup(setting.stop)

    def publish(self, *versions, executable=b'#!/bin/sh\nexit 0\n', **options):
        self.repository.publish([(version, executable) for version in versions], **options)

    def install(self):
        updater.update(self.root, self.keyring)

    def current(self):
        return (self.root / 'current').resolve().name

    def test_installs_signed_release_and_switches_current(self):
        self.publish('26.1029.61003')
        self.install()
        self.assertEqual(self.current(), 'release-26.1029.61003')
        executable = self.root / 'release-26.1029.61003' / updater.EXE
        self.assertTrue(os.access(executable, os.X_OK))

    def test_second_run_reuses_release_without_downloading_it_again(self):
        self.publish('26.1029.61003')
        self.install()
        self.repository.requests.clear()
        self.install()
        self.assertEqual(self.current(), 'release-26.1029.61003')
        self.assertEqual(self.repository.requests,
                         [f'{updater.REPO}/dists/stable/InRelease',
                          f'{updater.REPO}/dists/stable/main/binary-amd64/Packages'])

    def test_newest_version_is_compared_numerically(self):
        self.publish('26.803.81509', '26.1027.51404', '26.1029.61003')
        self.install()
        self.assertEqual(self.current(), 'release-26.1029.61003')

    def test_signature_from_an_unexpected_key_is_rejected(self):
        self.repository = Repository(self.other_home, 'other@example.com')
        self.publish('26.1029.61003')
        with self.assertRaises(ValueError):
            self.install()
        self.assertFalse((self.root / 'current').exists())

    def test_signature_from_an_untrusted_key_is_rejected(self):
        other = Repository(self.other_home, 'other@example.com')
        other.publish([('26.1029.61003', b'#!/bin/sh\nexit 0\n')])
        self.repository.files = other.files
        with self.assertRaises(ValueError):
            self.install()
        self.assertFalse((self.root / 'current').exists())

    def test_packages_hash_mismatch_is_rejected(self):
        self.publish('26.1029.61003')
        self.repository.files['dists/stable/main/binary-amd64/Packages'] += b'\n'
        with self.assertRaises(ValueError):
            self.install()

    def test_package_hash_mismatch_preserves_the_installed_release(self):
        self.publish('26.1029.61003')
        self.install()
        self.publish('26.1030.1')
        self.repository.files['pool/main/c/chatgpt/chatgpt_26.1030.1_amd64.deb'] = \
            deb_archive(b'#!/bin/sh\nexit 1\n')
        with self.assertRaises(ValueError):
            self.install()
        self.assertEqual(self.current(), 'release-26.1029.61003')

    def test_older_repository_index_does_not_downgrade_the_application(self):
        self.publish('26.1030.1')
        self.install()
        self.publish('26.1029.61003')
        self.repository.requests.clear()
        self.install()
        self.assertEqual(self.current(), 'release-26.1030.1')
        self.assertEqual(self.repository.requests,
                         [f'{updater.REPO}/dists/stable/InRelease',
                          f'{updater.REPO}/dists/stable/main/binary-amd64/Packages'])

    def test_archive_member_outside_the_release_is_rejected(self):
        self.publish('26.1029.61003', escape=True)
        with self.assertRaises(tarfile.FilterError):
            self.install()
        self.assertFalse((self.tmp / 'escape').exists())

    def test_expired_metadata_is_rejected(self):
        self.publish('26.1029.61003', expiry='Tue, 01 Jan 2019 00:00:00 UTC')
        with self.assertRaises(ValueError):
            self.install()

    def test_package_path_traversal_is_rejected(self):
        self.publish('26.1029.61003')
        packages = self.repository.files['dists/stable/main/binary-amd64/Packages']
        self.repository.files['dists/stable/main/binary-amd64/Packages'] = packages.replace(
            b'Filename: pool/', b'Filename: ../')
        body = (
            b'Suite: stable\nDate: Mon, 01 Jan 2029 00:00:00 UTC\n'
            b'Valid-Until: Tue, 01 Jan 2030 00:00:00 UTC\nSHA256:\n '
            + hashlib.sha256(self.repository.files['dists/stable/main/binary-amd64/Packages']).hexdigest().encode()
            + b' ' + str(len(self.repository.files['dists/stable/main/binary-amd64/Packages'])).encode()
            + b' main/binary-amd64/Packages\n'
        )
        self.repository.files['dists/stable/InRelease'] = self.repository.signature(body)
        with self.assertRaises(ValueError):
            self.install()

    def test_version_comparison_follows_debian_rules(self):
        self.assertGreater(updater.compare_versions('26.1029.61003', '26.1027.51404'), 0)
        self.assertLess(updater.compare_versions('1.0~beta1', '1.0'), 0)
        self.assertGreater(updater.compare_versions('1:0.1', '9.9'), 0)
        self.assertGreater(updater.compare_versions('1.0-2', '1.0-1'), 0)
        self.assertEqual(updater.compare_versions('1.0', '1.0-0'), 0)


class Pruning(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory(prefix='chatgpt-prune-test-')
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        for name in ('release-1.0', 'release-2.0', '.update-leftover'):
            directory = self.root / name
            directory.mkdir()
            executable = directory / updater.EXE
            executable.parent.mkdir(parents=True)
            executable.touch()
        (self.root / 'current').symlink_to('release-2.0')

    def test_running_and_current_releases_are_kept(self):
        running = {(self.root / 'release-1.0' / updater.EXE).resolve()}
        with patch.object(updater, 'running_executables', return_value=running):
            updater.prune(self.root)
        self.assertTrue((self.root / 'release-1.0').is_dir())
        self.assertTrue((self.root / 'release-2.0').is_dir())
        self.assertFalse((self.root / '.update-leftover').exists())

    def test_pruning_is_skipped_when_processes_cannot_be_inspected(self):
        with patch.object(updater, 'running_executables', return_value=None):
            updater.prune(self.root)
        self.assertTrue((self.root / 'release-1.0').is_dir())

    def test_unused_releases_are_removed(self):
        with patch.object(updater, 'running_executables', return_value=set()):
            updater.prune(self.root)
        self.assertFalse((self.root / 'release-1.0').exists())
        self.assertTrue((self.root / 'release-2.0').is_dir())


class Keyring(unittest.TestCase):
    def test_shipped_key_has_the_expected_fingerprint(self):
        output = subprocess.run(
            ['gpg', '--batch', '--with-colons', '--show-keys',
             str(HERE / 'chatgpt-desktop-repo-key.gpg')],
            check=True, capture_output=True, text=True,
        ).stdout
        fingerprints = [line.split(':')[9] for line in output.splitlines()
                        if line.startswith('fpr:')]
        self.assertEqual(fingerprints, ['3BFA0E4AE8B8CC16A2D9BA684A3B4A566C4660E4'])


if __name__ == '__main__':
    unittest.main()

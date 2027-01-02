# Maintainer: lucas007 <lucaszhou007@163.com>

# Rolling -git package of cv-cat/DouYin_Spider. Upstream ships no tags and is
# pure Python (plus optional nodejs snippets for some live/verification
# scenarios), so no build step is needed: sources are installed to
# /opt/douyin-spider and thin wrappers in /usr/bin put that dir on PYTHONPATH.
# pkgver() regenerates r<revcnt>.<shortsha> at build time; lilac only moves
# the pinned _commit forward (see lilac.yaml).
pkgname=douyin-spider-git
_commit='cfcfe0994dcb2ca5d2171f2dfbb24ba0ab7c3284'
pkgver=r149.cfcfe09
pkgrel=2
pkgdesc='Douyin (TikTok China) data crawler: works/comments/search, live-room monitoring, private messaging and creator publishing'
arch=('any')
url='https://github.com/cv-cat/DouYin_Spider'
# Upstream contains no LICENSE file; README states it is for learning and
# technical research only, and redistribution of illegal content is forbidden.
license=('LicenseRef-Proprietary')
depends=(
  'python>=3.9'
  'python-curl_cffi'
  'python-loguru'
  'python-lxml'
  'python-protobuf>=5.27'
  'python-cryptography'
  'python-ecdsa'
  'python-dotenv'
  'python-openpyxl'
  'python-qrcode'
  'python-requests'
  'python-urllib3'
  'python-websocket-client'
  'python-websockets'
  'python-jsbeautifier>=2.0.3'
  'python-rocksdict=0.3.29'
  # shadow package in this umbrella repo (PyPI `retry`; not in official
  # repos, do not confuse with AUR python-retryrequests)
  'python-retry'
  # All runtime deps are hard deps — the upstream project has no optional
  # feature set, and every module above is imported (lazily or at module
  # level) on some code path the project advertises. Splitting them into
  # optdepends made the package look "installed" while failing at runtime.
  'nodejs'
  'python-pillow'
  'python-opencv'
  'python-av'
  'python-zstandard'
  # shadow package in this umbrella repo (PyPI `blackboxprotobuf`, absent
  # from official repos and AUR) — decodes the private-message protobuf.
  'python-blackboxprotobuf'
)
makedepends=('git')
backup=('etc/douyin-spider/env')
source=(
  "douyin-spider::git+https://github.com/cv-cat/DouYin_Spider.git#commit=$_commit"
  'douyin-spider.install'
  'douyin-spider-wrapper'
  'douyin-spider-live-wrapper'
  'douyin-spider-cli.py'
)
# The git source is validated by the pinned #commit=; per Arch conventions
# VCS sources use SKIP. A real checksum would break on every _commit bump
# (lilac moves _commit forward without touching the sums).
sha512sums=('SKIP'
            '71aa2131f0adcadaecb32abdb86c224df9b43f7f6c269196e9e7993a6b89407c2a62b6ae18c55ce5afecb964537810459289949cebced697490fe4cc420f74d2'
            '577a5908755969932a48227529ad8f266f2815fa6abc2c5436bec2ecc2ef4fce78b8dc9c0df8c0b46e2b75d0c917ae6a989a26ff38970f4829622cad41e0741e'
            '0bd4ee8ca7f7ad80fd365f2129141c56ab163ca8bfcf6c94a87024589f7307cc821bd9a00ee80c9b640666f70c5c0fcd56a971c3c12dbd02b7ca32841c1f5d4a'
            '354870a20562b3237338daf73358bf8af70184ecc538194bceefafc8ab7b5f1a76df344e709b1d7c4dc6bfc8751d3288f8e60a426cba8374593c69c4dfe9a7d2')

pkgver() {
  cd douyin-spider
  printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

prepare() {
  cd douyin-spider
  # tests and the webcast proto reverse-engineering tooling are not needed at
  # runtime; .env.example is re-shipped as /etc (see package()).
  rm -rf tests dy_live/protobuf/webcast_proto_re newsign
  rm -f requirements.txt uv.lock pyproject.toml Dockerfile \
    .pre-commit-config.yaml
}

package() {
  cd douyin-spider
  install -dm755 "$pkgdir/opt/$pkgname"
  cp -a author builder dy_apis dy_live static utils \
    "$pkgdir/opt/$pkgname/"
  for _f in main.py private_history.py quick_publish.py README.md; do
    install -m644 "$_f" "$pkgdir/opt/$pkgname/$_f"
  done
  install -Dm644 .env.example "$pkgdir/etc/douyin-spider/env"
  install -dm755 "$pkgdir/var/lib/douyin-spider"
  install -Dm755 "$srcdir/douyin-spider-wrapper" \
    "$pkgdir/usr/bin/douyin-spider"
  install -Dm755 "$srcdir/douyin-spider-live-wrapper" \
    "$pkgdir/usr/bin/douyin-spider-live"
  # CLI entry script (installed to /usr/lib, invoked by the wrappers above)
  install -Dm644 "$srcdir/douyin-spider-cli.py" \
    "$pkgdir/usr/lib/$pkgname/douyin-spider-cli.py"
  # Upstream ships no LICENSE file; the README states the code is for
  # learning and technical research only. Keep the README (already copied
  # above) as the license-bearing text for LicenseRef-Proprietary.
  install -Dm644 README.md "$pkgdir/usr/share/licenses/$pkgname/README.md"
}

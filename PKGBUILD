# Maintainer: lucas007 <lucaszhou007@163.com>

# Rolling -git package of cv-cat/DouYin_Spider. Upstream ships no tags and is
# pure Python (plus optional nodejs snippets for some live/verification
# scenarios), so no build step is needed: sources are installed to
# /opt/douyin-spider and thin wrappers in /usr/bin put that dir on PYTHONPATH.
# pkgver() regenerates r<revcnt>.<shortsha> at build time; lilac only moves
# the pinned _commit forward (see lilac.yaml).
pkgname=douyin-spider-git
_commit='024e4dc9677dfb1329831c97513e215cd61ee33d'
pkgver=r147.024e4dc
pkgrel=1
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
  'python-jsbeautifier=2.0.3'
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
)
sha512sums=('b411912e469c31353479ce4d5996a62fb2c87f05ae975e7fad4d23473811eb2a27bae9e0f4c3420f8e73269fd8f9b90feb3869d3c44f02331c1f4f5dab66a211'
            '4ae0339e6b1a93aa7f4c0f58d76b2095fe2fbb9bad1950887a41595d883564d97477d9f506ff6784147a07b22b80c47d7a6174184491243047e796b17efc59d2'
            '5d22a705e91269016421aecb61ed61cf31656e654b1e5f743b1e35c33660c9410923a97615931ece1a6cfe7b694eef9be89877d354815317cda0217c954966d4'
            '3fb78dd0b3b0ad251250421abafa751dedfcd759b8cd2f8c1522a686114d325e861c3638db5a644099dc36b711f1fb513289d3f8a9281fc0e8bb3cd36cdd8544')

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
  # Upstream ships no LICENSE file; the README states the code is for
  # learning and technical research only. Keep the README (already copied
  # above) as the license-bearing text for LicenseRef-Proprietary.
  install -Dm644 README.md "$pkgdir/usr/share/licenses/$pkgname/README.md"
}

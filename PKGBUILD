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
)
optdepends=(
  'nodejs: optional node 18+ runtime for a few live-room / challenge sign scenarios (main signing path is pure Python)'
  'python-pillow: image handling in the creator-publish path'
  'python-opencv: video/image publishing helpers (lazy imports)'
  'python-av: video upload helpers for creator publishing (lazy import)'
  'python-blackboxprotobuf: decode the private-message conversation-info protobuf (lazy import, graceful degradation without it)'
  'python-zstandard: tar.zstd archive reading/writing for live-room replay (upstream imports the deprecated backports.zstd shim, which resolves on modern Pythons via this module)'
)
makedepends=('git')
backup=('etc/douyin-spider/.env')
source=(
  "douyin-spider::git+https://github.com/cv-cat/DouYin_Spider.git#commit=$_commit"
  'douyin-spider.install'
  'douyin-spider-wrapper'
  'douyin-spider-live-wrapper'
)
sha512sums=('SKIP'
            '7b15f068560498343133352e546970076cf249a0b2585843ab58054a0003e7b4eb2b507a1f040e15fedcff6b08faa26cbbac771c9d92d3799ed9c8f85ca2cf77'
            'edea41bd2d70268da0c3c499cb81b476a425e766535fd06af34b1f97d38bb1f32e6040b1e19212e6ff7ae16736a778c469c1a5619e57565dc305f3038247eed8'
            '4d5c98a1ad20749819062561bdf87f4d95b32c4326e9cd7081bac165694eb553651bfb325aa4f974e19541737ec65d63be2710ea6da9777db58e05725c8d590f')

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
  install -Dm644 .env.example "$pkgdir/etc/douyin-spider/.env"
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

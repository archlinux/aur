# Maintainer: Palash <via github.com/debpalash>
# AUR source package for Opal — builds from the release tarball.
# push-to-aur.sh replaces pkgver from the release tag before publication and
# updpkgsums fills the checksum once that tag is public.
pkgname=opal-media-player
pkgver=0.9.10
pkgrel=1
pkgdesc="Play everything — media player, universal search, torrent streaming, local AI, one native binary"
arch=('x86_64')
url="https://github.com/OpalPlayer/OpalPlayer"
license=('GPL-3.0-only')
depends=(
    'mpv'
    'sdl2'
    'sqlite'
    'libtorrent-rasterbar'
    'curl'
    'ffmpeg'
    'libwebp'
    'python' # torrent search runs `python3 engines/nova2.py`
)
makedepends=(
    'zig>=0.17.0'
    'gcc'
    'pkgconf'
    'boost'
)
optdepends=(
    'yt-dlp: YouTube playback and downloads'
    'streamlink: live stream resolution'
    'onnxruntime: OCR bubble detection'
)
source=("OpalPlayer-$pkgver.tar.gz::https://github.com/OpalPlayer/OpalPlayer/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('974a94b93abf1e484c9435ca53d51e401628778436b4757619500c26f0e2fea1')

build() {
    cd "OpalPlayer-$pkgver"

    # build.zig compiles libtorrent_wrapper.so itself (with its SONAME and full
    # RELRO). Do NOT pre-build it here: a hand-rolled g++ line without
    # -Wl,-soname made the linker record the absolute $srcdir path as the
    # exe's DT_NEEDED, and build.zig skips an up-to-date .so, so the installed
    # binary could not load once makepkg removed $srcdir.
    # -fsys=sdl2 links the system SDL2 (Wayland support); the binary carries
    # $ORIGIN/../lib/opal in its rpath, matching the install layout below.
    # Pin x86_64_v2 so AUR builds stay portable.
    zig build -Doptimize=ReleaseSafe -Dsystem-webp=true -fsys=sdl2 -Dcpu=x86_64_v2
}

package() {
    cd "OpalPlayer-$pkgver"

    install -Dm755 zig-out/bin/opal          "$pkgdir/usr/bin/opal"
    install -Dm755 zig-out/bin/opal-mcp      "$pkgdir/usr/bin/opal-mcp"
    install -Dm755 libtorrent_wrapper.so     "$pkgdir/usr/lib/opal/libtorrent_wrapper.so"
    # Runtime resources: main.zig's detectResourceRoot roots them at /usr/lib/opal
    # (torrent search, browser scraper, Plugins page, Web Remote). Same layout as
    # the -bin package and packaging/nfpm.yaml.
    cp -r engines                            "$pkgdir/usr/lib/opal/engines"
    install -Dm755 scripts/camoufox_bridge.py "$pkgdir/usr/lib/opal/scripts/camoufox_bridge.py"
    cp -r web                                "$pkgdir/usr/lib/opal/web"
    install -Dm644 assets/logo.svg           "$pkgdir/usr/lib/opal/web/icon.svg"
    install -Dm644 data/plugins-manifest.json  "$pkgdir/usr/lib/opal/plugins-manifest.json"
    install -Dm644 data/manga-sources-sfw.json "$pkgdir/usr/lib/opal/manga-sources-sfw.json"
    install -Dm644 packaging/opal.desktop    "$pkgdir/usr/share/applications/opal.desktop"
    install -Dm644 assets/logo.svg           "$pkgdir/usr/share/icons/hicolor/scalable/apps/opal.svg"
    install -Dm644 docs/licenses/libwebp.txt "$pkgdir/usr/share/licenses/$pkgname/libwebp.txt"
    install -Dm644 LICENSE                   "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

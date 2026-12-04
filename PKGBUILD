# Maintainer: Palash <via github.com/debpalash>
# AUR binary package for Opal — repackages the official release tarball.
# push-to-aur.sh replaces pkgver from the release tag before publication and
# updpkgsums fills the checksum once that artifact is public.
pkgname=opal-media-player-bin
pkgver=0.9.9
pkgrel=1
pkgdesc="Play everything — media player, universal search, torrent streaming, local AI (official binary)"
arch=('x86_64')
url="https://github.com/debpalash/Opal"
license=('GPL-3.0-only')
provides=("opal-media-player=$pkgver")
conflicts=('opal-media-player')
depends=(
    'mpv'
    'sdl2'
    'sqlite'
    'libtorrent-rasterbar'
    'curl'
    'ffmpeg'
    'python' # torrent search runs `python3 engines/nova2.py`
)
optdepends=(
    'yt-dlp: YouTube playback and downloads'
    'streamlink: live stream resolution'
    'onnxruntime: OCR bubble detection'
)
makedepends=('gcc' 'boost' 'pkgconf')
source=(
    "https://github.com/debpalash/Opal/releases/download/v$pkgver/opal-$pkgver-linux-x86_64.tar.gz"
    "Opal-$pkgver.tar.gz::https://github.com/debpalash/Opal/archive/refs/tags/v$pkgver.tar.gz"
)
sha256sums=('df175bf9706d1e104e91ab5e5015bee2b59321c533129954d4ee0b123f8c7238'
            'b83a53d9139421c26fb7ce32ac6c457907c721c431013d711b6c2804e683b62e')

build() {
    # The wrapper owns the C++ ABI. Rebuild it against the Arch libtorrent
    # installed at package build time, without rebuilding the Opal binary.
    # Full RELRO by hand: makepkg's hardening LDFLAGS are not on this line.
    cd "Opal-$pkgver"
    g++ -std=c++17 -O3 -shared -fPIC -Wl,-soname,libtorrent_wrapper.so \
        -Wl,-z,relro -Wl,-z,now \
        $(pkg-config --cflags libtorrent-rasterbar) src/torrent_wrapper.cpp \
        -o "$srcdir/opal-$pkgver-linux-x86_64/libtorrent_wrapper.so" \
        $(pkg-config --libs libtorrent-rasterbar)
}

package() {
    cd "opal-$pkgver-linux-x86_64"

    # The binary's rpath includes $ORIGIN/../lib/opal, so the wrapper lib
    # resolves from /usr/lib/opal without ldconfig fiddling.
    install -Dm755 opal                       "$pkgdir/usr/bin/opal"
    install -Dm755 opal-mcp                   "$pkgdir/usr/bin/opal-mcp"
    install -Dm755 libtorrent_wrapper.so      "$pkgdir/usr/lib/opal/libtorrent_wrapper.so"
    cp -r engines                             "$pkgdir/usr/lib/opal/engines"
    install -Dm755 scripts/camoufox_bridge.py "$pkgdir/usr/lib/opal/scripts/camoufox_bridge.py"
    cp -r web                                "$pkgdir/usr/lib/opal/web"
    install -Dm644 plugins-manifest.json      "$pkgdir/usr/lib/opal/plugins-manifest.json"
    install -Dm644 manga-sources-sfw.json     "$pkgdir/usr/lib/opal/manga-sources-sfw.json"
    install -Dm644 opal.desktop               "$pkgdir/usr/share/applications/opal.desktop"
    install -Dm644 opal.svg                   "$pkgdir/usr/share/icons/hicolor/scalable/apps/opal.svg"
    install -Dm644 licenses/libwebp.txt "$pkgdir/usr/share/licenses/$pkgname/libwebp.txt"
    install -Dm644 LICENSE                    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

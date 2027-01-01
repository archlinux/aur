# Maintainer: Lucas Gabriel <g at 11xx dot org>
pkgname=muzaiten-git
pkgver=0.0.0
pkgrel=5
# Preserve upgrade ordering from the timestamp-based VCS package versions.
epoch=1
pkgdesc="Native music player for local libraries, with ratings and scrobbling"
arch=('x86_64')
url="https://github.com/11xx/muzaiten"
license=('Unlicense' 'Unicode-3.0' 'OGDL-Taiwan-1.0' 'Apache-2.0')
depends=('taglib' 'chromaprint' 'gstreamer' 'gst-plugins-base-libs' 'glib2' 'libsecret' 'libsodium' 'zstd' 'zlib' 'sqlite' 'curl' 'json-c' 'libutf8proc' 'systemd-libs' 'ffmpeg' 'libpipewire' 'mimalloc' 'libpng' 'libjpeg-turbo' 'libwebp' 'libtiff' 'giflib' 'libjxl' 'sdl3' 'freetype2' 'harfbuzz' 'fontconfig' 'python')
makedepends=('git' 'cmake' 'ninja' 'pkgconf' 'vulkan-headers' 'at-spi2-core')
optdepends=('gst-plugins-good: extra audio decoders and sinks'
            'gst-plugin-pipewire: PipeWire audio output'
            'gst-plugins-bad: additional codecs and native DSF DSD playback'
            'gst-libav: DSD demux and DSD-to-PCM decode'
            'mpd: browse an MPD library alongside local sources'
            'yt-dlp: enrich YouTube playlist imports with metadata'
            'muzaiten-features-clap: optional semantic audio analysis and search provider')
provides=('muzaiten')
conflicts=('muzaiten' 'muzaiten-bin')
source=("$pkgname::git+https://github.com/11xx/muzaiten.git")
sha256sums=('SKIP')

pkgver() {
    cd "$srcdir/$pkgname"
    python tools/version.py
}

build() {
    # No default Last.fm credentials are baked into source builds; users add
    # their own key in Scrobblers > Last.fm API settings.
    cmake -S "$pkgname" -B build -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_INTERPROCEDURAL_OPTIMIZATION=ON \
        -DMUZAITEN_UMBER_DEV_TOOLS=OFF \
        -DBUILD_TESTING=OFF
    cmake --build build
}

package() {
    DESTDIR="$pkgdir" cmake --install build
    if [[ -d "$pkgdir/usr/share/licenses/muzaiten" ]]; then
        mv "$pkgdir/usr/share/licenses/muzaiten" "$pkgdir/usr/share/licenses/$pkgname"
    fi
}

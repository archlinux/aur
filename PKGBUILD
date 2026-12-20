# Maintainer: czyt <czytcn@gmail.com>

pkgname=rockshot-bin
pkgver=0.6.14
pkgrel=1
pkgdesc="Screenshot, annotation, offline OCR, translation and clipboard manager for X11 and Wayland"
arch=('x86_64' 'aarch64')
url="https://github.com/joeseesun/rockshot-linux"
license=('BSD-3-Clause')
# The release is a self-contained .NET publish directory. Its launcher finds
# the runtime, assemblies and fonts next to itself, so the whole directory has
# to stay together.
depends=(
    'brotli'
    'bzip2'
    'fontconfig'
    'freetype2'
    'gcc-libs'
    'glibc'
    'libice'
    'libpng'
    'libsm'
    'libx11'
    'openssl'
    'zlib'
)
optdepends=(
    'ffmpeg: screen recording'
    'grim: screenshots on Wayland'
    'scrot: screenshots on X11'
    'tesseract: offline OCR'
    'tesseract-data-chi_sim: offline OCR of Simplified Chinese'
    'wl-clipboard: clipboard support on Wayland'
    'xclip: clipboard support on X11'
    'xdotool: window and input automation'
)
provides=('rockshot')
conflicts=('rockshot' 'rockshot-git')
options=('!strip' '!debug')

_releases_url="https://github.com/joeseesun/rockshot-linux/releases/download/v${pkgver}"
source=(
  "rockshot-icon-1024.png::https://raw.githubusercontent.com/joeseesun/rockshot-linux/v${pkgver}/assets/brand/rockshot-icon-1024.png"
  "LICENSE-${pkgver}::https://raw.githubusercontent.com/joeseesun/rockshot-linux/v${pkgver}/LICENSE"
  "THIRD_PARTY_NOTICES-${pkgver}.md::https://raw.githubusercontent.com/joeseesun/rockshot-linux/v${pkgver}/THIRD_PARTY_NOTICES.md"
)
source_x86_64=("${pkgname}-${pkgver}-x64.tar.gz::${_releases_url}/rockshot-${pkgver}-linux-x64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-arm64.tar.gz::${_releases_url}/rockshot-${pkgver}-linux-arm64.tar.gz")
sha256sums=('39952dcb7b5e9c709b19013ec49315700469e5ef5e1d0af3758fc57661d65544'
            '54246edeab4c205c56dace424f94dc5a6f721e03b750391280703d6acd24b2aa'
            'cf79315b0cdb1e9a3cd65c6a9972a64962e6045eb5efc1f37191af7d6acaec16')
sha256sums_x86_64=('3756d453267486eab092ab5bee6196d7e5a00df4ce55f0bf3c4a0750b1c0d291')
sha256sums_aarch64=('9dfe84f15a819634ad16a5c7c9c109db6e7c045d2e57056a2cdeea8e31550ede')

package() {
    local _archive
    case "$CARCH" in
        x86_64)  _archive="${pkgname}-${pkgver}-x64.tar.gz" ;;
        aarch64) _archive="${pkgname}-${pkgver}-arm64.tar.gz" ;;
        *) echo "unsupported architecture: $CARCH" >&2; return 1 ;;
    esac

    install -dm755 "${pkgdir}/usr/lib/rockshot"
    bsdtar --no-same-owner -xf "${srcdir}/${_archive}" \
        -C "${pkgdir}/usr/lib/rockshot"

    install -dm755 "${pkgdir}/usr/bin"
    ln -s ../lib/rockshot/rockshot "${pkgdir}/usr/bin/rockshot"

    install -Dm644 /dev/stdin \
        "${pkgdir}/usr/share/applications/ai.qiaomu.rockshot.desktop" <<'EOF'
[Desktop Entry]
Type=Application
Version=1.0
Name=Rockshot
GenericName=Screenshot & Clipboard Manager
Comment=Screenshot, annotation, OCR, Bob-style translation, and clipboard library
Exec=/usr/bin/rockshot %u
Icon=ai.qiaomu.rockshot
Terminal=false
StartupNotify=false
Categories=Utility;Graphics;
MimeType=x-scheme-handler/rockshot;
Keywords=screenshot;ocr;translate;clipboard;annotate;recording;
EOF

    install -Dm644 "${srcdir}/rockshot-icon-1024.png" \
        "${pkgdir}/usr/share/icons/hicolor/512x512/apps/ai.qiaomu.rockshot.png"

    install -Dm644 "${srcdir}/LICENSE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/THIRD_PARTY_NOTICES-${pkgver}.md" \
        "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES.md"
}

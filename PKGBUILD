# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from DeepSeek V4.1 Flash.
pkgname=yourflix-bin
pkgver=0.1.3
pkgrel=1
pkgdesc="Video player for Linux that shows your local media files in a beautiful Netflix-like interface (prebuilt)"
arch=('x86_64')
url="https://github.com/itsfoss/yourflix"
license=('GPL-3.0-only')
depends=('gtk3' 'libepoxy' 'mpv' 'zlib' 'gcc-libs' 'glibc')
provides=('yourflix')
conflicts=('yourflix')
options=('!strip' '!debug')
makedepends=('patchelf')

source=("${pkgname}-${pkgver}-linux-x64.tar.xz::${url}/releases/download/v${pkgver}/yourflix-${pkgver}-linux-x64.tar.xz"
        "LICENSE::${url}/raw/v${pkgver}/LICENSE")
sha256sums=('ed44e09a9da8f7c727aa63ff2aafc9270c96243f3766dcf77b7196f6e9501232'
            'e57f1c320b8cf8798a7d2ff83a6f9e06a33a03585f6e065fea97f1d86db84052')

package() {
    # The Flutter Linux bundle resolves its data/ and lib/ relative to the
    # executable, so install the whole self-contained tree under /opt.
    install -d "${pkgdir}/opt/yourflix"
    cp -a "${srcdir}/yourflix-${pkgver}-linux-x64/app/." "${pkgdir}/opt/yourflix/"

    # The shipped plugin .so files carry a build-time RUNPATH
    # (/home/runner/work/yourflix/...); point it at the lib/ dir they live in.
    local _so
    for _so in "${pkgdir}"/opt/yourflix/lib/*.so; do
        patchelf --set-rpath '$ORIGIN' "$_so"
    done

    install -Dm644 "${srcdir}/yourflix-${pkgver}-linux-x64/io.github.itsfoss.YourFlix.svg" \
        "${pkgdir}/usr/share/icons/hicolor/scalable/apps/io.github.itsfoss.YourFlix.svg"

    install -d "${pkgdir}/usr/bin"
    ln -s /opt/yourflix/yourflix "${pkgdir}/usr/bin/yourflix"

    install -Dm644 /dev/stdin "${pkgdir}/usr/share/applications/io.github.itsfoss.YourFlix.desktop" << 'DESKTOP_EOF'
[Desktop Entry]
Type=Application
Name=YourFlix
Comment=Watch your movie and TV library
Exec=yourflix %U
Icon=io.github.itsfoss.YourFlix
Terminal=false
Categories=AudioVideo;Video;Player;
Keywords=movies;tv;shows;video;player;mpv;
StartupWMClass=io.github.itsfoss.YourFlix
DESKTOP_EOF

    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

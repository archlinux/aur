# Maintainer: Adrian <adrian@mxlinux.org>

# PKGBUILD for building on the Open Build Service.
#
# OBS imports debs/*.tar.xz and arch/* before building offline. Shared
# releases use the Debian source archive. Arch-only tags get a separate
# archive with the same src/ layout and the tag as pkgver.

pkgname=mx-cleanup
pkgver=26.12.2arch
pkgrel=1
pkgdesc="GUI for system cleanup and maintenance"
arch=('x86_64' 'i686')
url="https://github.com/mxlinux/mx-cleanup"
license=('GPL3')
depends=('qt6-base' 'polkit')
makedepends=('cmake' 'ninja' 'qt6-tools')

# makepkg looks for this next to the PKGBUILD, not inside the unpacked source,
# so arch/mx-cleanup.install is a copy of the one in the repository root.
install=mx-cleanup.install

source=("https://github.com/MX-Linux/mx-cleanup/archive/refs/tags/26.12.2arch.tar.gz")
sha256sums=('d573a363af326f4b5e5aed3394f78465ce56cc2a770255ea565e04719016a6f3')

_srcdir="mx-cleanup-26.12.2arch"

build() {
    cd "${srcdir}/${_srcdir}"

    rm -rf build

    # CMake requires a numeric version even for Arch-only tags.
    cmake -G Ninja \
        -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DHELPER_INSTALL_DIR=/usr/lib/mx-cleanup \
        -DCMAKE_EXPORT_COMPILE_COMMANDS=ON \
        -DPROJECT_VERSION_OVERRIDE="${pkgver%arch}"

    cmake --build build --parallel
}

package() {
    cd "${srcdir}/${_srcdir}"

    install -Dm755 build/mx-cleanup "${pkgdir}/usr/bin/mx-cleanup"

    # "install -D" with several sources needs -t, and then creates the
    # destination directory itself, so the separate install -dm755 is gone. No
    # error suppression either: the old "2>/dev/null || true" swallowed a glob
    # that matched nothing, shipping the package with no translations at all.
    install -Dm644 -t "${pkgdir}/usr/share/mx-cleanup/locale/" build/*.qm

    install -dm755 "${pkgdir}/usr/lib/mx-cleanup"
    install -Dm755 build/helper "${pkgdir}/usr/lib/mx-cleanup/helper"
    install -Dm755 scripts/helper-terminal-keep-open "${pkgdir}/usr/lib/mx-cleanup/helper-terminal-keep-open"

    install -Dm644 build/org.mxlinux.pkexec.mx-cleanup-helper.policy \
        "${pkgdir}/usr/share/polkit-1/actions/org.mxlinux.pkexec.mx-cleanup-helper.policy"

    install -Dm644 mx-cleanup.desktop "${pkgdir}/usr/share/applications/mx-cleanup.desktop"

    install -Dm644 images/mx-cleanup.png "${pkgdir}/usr/share/icons/hicolor/256x256/apps/mx-cleanup.png"

    install -dm755 "${pkgdir}/usr/share/doc/mx-cleanup"
    if [ -d help ]; then
        cp -r help/* "${pkgdir}/usr/share/doc/mx-cleanup/" 2>/dev/null || true
    fi
    # namcap flags a declared license= with nothing under
    # /usr/share/licenses. The file is in the source; it was simply never
    # installed.
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

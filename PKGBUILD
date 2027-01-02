# Maintainer: Adrian <adrian@mxlinux.org>

# PKGBUILD for building on the Open Build Service.
#
# OBS build VMs have no network, so every source has to be present in the
# package's OBS sources before the build starts. This consumes the Debian
# native tarball that release builds commit to debs/ - it carries the complete
# source tree - instead of fetching a GitHub tarball the way aur/PKGBUILD does.
#
# Keep pkgver in step with debian/changelog: it names the tarball.
#
# mx-conky.install has to be uploaded to the OBS package next to this file.
# makepkg reads install= from the PKGBUILD's own directory before it unpacks
# anything, so the copy inside the tarball is never seen.

pkgname=mx-conky
pkgver=27.01
pkgrel=1
pkgdesc="MX Conky - Conky configuration tool, for MX, antiX, and Arch Linux"
arch=('x86_64' 'i686')
url="https://mxlinux.org"
license=('GPL3')
depends=('conky' 'qt6-base')
makedepends=('cmake' 'ninja' 'qt6-tools')
source=("https://github.com/MX-Linux/mx-conky/archive/refs/tags/27.01.tar.gz")
sha256sums=('cd0ca4da11af24f1ecabcb4b51348d391703b03ac2e3e853435e4a58fb1739cd')
install=mx-conky.install

# dpkg-source packed this tarball from a directory called "src", so that - not
# ${pkgname}-${pkgver} - is what it unpacks to.
_srcdir="mx-conky-27.01"

build() {
    cd "${srcdir}/${_srcdir}"

    cmake -G Ninja \
        -B build \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_EXPORT_COMPILE_COMMANDS=ON \
        -DPROJECT_VERSION_OVERRIDE="${pkgver}"

    cmake --build build --parallel
}

package() {
    cd "${srcdir}/${_srcdir}"

    # Install binary
    install -Dm755 build/mx-conky "${pkgdir}/usr/bin/mx-conky"

    # Install translations
    # "install -D" with several sources needs -t, and then creates the
    # destination directory itself, so the separate install -dm755 is gone. No
    # error suppression either: the old "2>/dev/null || true" swallowed a glob
    # that matched nothing, shipping the package with no translations at all.
    install -Dm644 -t "${pkgdir}/usr/share/mx-conky/locale/" build/*.qm

    # Install desktop file
    install -Dm644 mx-conky.desktop "${pkgdir}/usr/share/applications/mx-conky.desktop"

    # Install icons
    install -Dm644 icons/mx-conky.png "${pkgdir}/usr/share/icons/hicolor/64x64/apps/mx-conky.png" 2>/dev/null || true
    install -Dm644 icons/mx-conky.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/mx-conky.svg"

    # Install documentation
    install -dm755 "${pkgdir}/usr/share/doc/mx-conky"

    # -t is required: "install -D" treats its last argument as a file
    # path even with one source, so this failed with "cannot create regular
    # file '.../man1/': Not a directory" and the suppression hid it.
    install -Dm644 -t "${pkgdir}/usr/share/man/man1/" help/*.1
    if [ -d help ]; then
        for help_file in help/*.html help/*.jpg help/*.png help/*.css; do
            [ -f "$help_file" ] && install -Dm644 "$help_file" "${pkgdir}/usr/share/doc/mx-conky/$(basename "$help_file")"
        done
    fi
    if [ -f debian/changelog ]; then
        gzip -9 -c debian/changelog > "${pkgdir}/usr/share/doc/mx-conky/changelog.gz"
    fi

    # Install license and icon credit
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    if [ -f MXConky_IconCredit ]; then
        install -Dm644 MXConky_IconCredit "${pkgdir}/usr/share/doc/mx-conky/MXConky_IconCredit"
    fi
}

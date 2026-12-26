# Maintainer: Bink <B-Interactive@users.noreply.github.com>

pkgname=texturepacker-6.0.1
_givenname=texturepacker
pkgver=6.0.1
pkgrel=3
pkgdesc="Sprite sheet creator and image optimizer. This version (6.0.1) is the last to support ATF and PVR(v2) formats, as these were removed from 6.0.2 onward."
arch=('x86_64')
url="https://www.codeandweb.com/$_givenname"
license=("LicenseRef-TexturePacker")
install="$_givenname.install"
depends=(
    hicolor-icon-theme
    libgcc
    libstdc++
)
provides=(texturepacker)
conflicts=(texturepacker)
source=("https://www.codeandweb.com/download/$_givenname/${pkgver}/TexturePacker-${pkgver}.deb")
b2sums=('f12f36e3332c85f3a0ba5f8b2baa6cab298ceabe060ac85ae8024a6af0d0551aa7fed77a67b9bc797a73acc789b2355b618ea5e5ec1280e4a2a851ca8c46583b')

build() {
    ar -x "TexturePacker-${pkgver}.deb"
}

package() {
    cd "${srcdir}"/ || exit

    # Extract to the $pkgdir.
    tar xJf data.tar.xz -C "${pkgdir}/"

    # Enter $pkgdir.
    cd "${pkgdir}"/usr/lib/$_givenname/ || exit

    install -Dm644 "${pkgdir}/usr/share/$_givenname/documents/LicenseAgreement.txt" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LicenseAgreement.txt"
}

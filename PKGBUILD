# Maintainer: Abubakar Omer <aur@aolabs.dev>

pkgname=talanoa-bin
pkgver=1.3.3
pkgrel=1
pkgdesc="Email that feels like a messenger. Your mail stays on your computer."
arch=('x86_64')
url="https://talanoa.email"
license=('LicenseRef-Talanoa')
depends=('alsa-lib' 'at-spi2-core' 'cairo' 'gtk3' 'gvfs' 'libcups' 'libdrm' 'libnotify' 'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxkbcommon' 'libxrandr' 'libxtst' 'mesa' 'nspr' 'nss' 'pango' 'xdg-utils')
optdepends=('gnome-keyring: keep account secrets in the system keyring')
options=('!debug' '!strip' '!emptydirs')
install=${pkgname}.install
source=("https://github.com/talanoa-email/desktop-releases/releases/download/v${pkgver}/talanoa_${pkgver}_amd64.deb"
        'LICENSE')
sha224sums=('88f3334e0fbf91609152b0f71a518e9a22b375e480e1d8c0426b794a'
            'cc32da149ab7b236f9969f9e07fdb243c6db7ead53fef6c7256eca4e')

package(){
    bsdtar -xf data.tar.* -C "${pkgdir}"
    cd "${pkgdir}"
    install -D -m644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -D -m644 "usr/lib/talanoa/LICENSES.chromium.html" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES.chromium.html"
    install -D -m644 "usr/share/doc/talanoa/copyright" "${pkgdir}/usr/share/licenses/${pkgname}/COPYRIGHT"
    rm -rf "usr/share/doc"
}

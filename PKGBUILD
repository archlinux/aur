# Maintainer: Nico <d3sox at protonmail dot com>
pkgname=charles-bundled-java
pkgver=5.2.4
pkgrel=1
pkgdesc="Web debugging proxy application (Standalone version using bundled Java)"
arch=('x86_64')
url="https://www.charlesproxy.com"
license=('LicenseRef-Charles')
conflicts=('charles')
provides=('charles')
depends=('hicolor-icon-theme' 'libgcc' 'libstdc++')
# the APT pool only keeps the latest version, the release tarballs stay available
source=("${url}/assets/release/${pkgver}/charles-proxy-${pkgver}_x86_64.tar.gz")
sha256sums=('d52fbfd2e0d0d266927ce024bcdf6f90408d0a194d40101e854fdf1bdf22c138')

package() {
    cd charles
    install -Dm755 bin/charles "${pkgdir}/usr/bin/charles5"
    # stop ^- from appearing in home directory
    sed -i 's/\^-/\/dev\/null/' "${pkgdir}/usr/bin/charles5"

    install -d "${pkgdir}/usr/lib" "${pkgdir}/usr/share/icons"
    cp -r --preserve=mode,timestamps lib "${pkgdir}/usr/lib/charles-proxy5"
    cp -r --preserve=mode,timestamps icon "${pkgdir}/usr/share/icons/hicolor"
    install -Dm644 charles-proxy5.desktop -t "${pkgdir}/usr/share/applications"
    install -Dm644 etc/mime/charles-proxy5.xml -t "${pkgdir}/usr/share/mime/packages"
}

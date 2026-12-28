# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=reach-bin
_pkgname=reach
pkgver=0.9.7
pkgrel=1
pkgdesc="SSH client and remote server manager with tabbed terminals and an SFTP browser"
arch=('x86_64')
url="https://github.com/alexandrosnt/reach"
license=('MIT')
depends=('alsa-lib' 'gtk3' 'webkit2gtk-4.1')
optdepends=('libayatana-appindicator: tray icon')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/alexandrosnt/reach/v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::${url}/releases/download/v${pkgver}/Reach_${pkgver}_amd64.deb")
noextract=("${_pkgname}-${pkgver}-x86_64.deb")
sha256sums=('015d4048f2eacd0e692ffea5b85535969c54920135c82fcca6e86d51361f587f')
sha256sums_x86_64=('916858cfd15e6d75a4c3efe59c0ea6eeb378238e23d27b9903f2a1fefaa8b187')

package() {
  bsdtar -xOf "${_pkgname}-${pkgver}-${CARCH}.deb" 'data.tar.*' | bsdtar -xpf - -C "${pkgdir}"
  sed -i 's/^Categories=$/Categories=Network;RemoteAccess;/' "${pkgdir}/usr/share/applications/Reach.desktop"
  find "${pkgdir}" -type d -exec chmod 755 {} +
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=switchshuttle-bin
_pkgname=switchshuttle
pkgver=2.3.1
pkgrel=1
pkgdesc="Tray app that runs predefined commands in your terminal emulator"
arch=('x86_64')
url="https://github.com/s00d/switchshuttle"
license=('MIT')
depends=('gtk3' 'webkit2gtk-4.1' 'libayatana-appindicator')
provides=("${_pkgname}")
conflicts=("${_pkgname}")
options=('!strip' '!debug')
source=("${_pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/s00d/switchshuttle/app-v${pkgver}/LICENSE")
source_x86_64=("${_pkgname}-${pkgver}-x86_64.deb::${url}/releases/download/app-v${pkgver}/switch-shuttle_${pkgver}_amd64.deb")
noextract=("${_pkgname}-${pkgver}-x86_64.deb")
sha256sums=('a49d27386610a55c788522a1a4e7c542b421204b28d71d7393ff27f858b713c0')
sha256sums_x86_64=('c6a41d1d908cb4d90eaab379cdbb1643414cc0972185d8036c92a21c4e576970')

package() {
  bsdtar -xOf "${_pkgname}-${pkgver}-${CARCH}.deb" 'data.tar.*' | bsdtar -xpf - -C "${pkgdir}"
  sed -i -e 's/^Categories=$/Categories=Utility;/' -e 's/^Name=switch-shuttle$/Name=SwitchShuttle/' \
    "${pkgdir}/usr/share/applications/switch-shuttle.desktop"
  rm -f "${pkgdir}/usr/lib/switch-shuttle/icons/"{icon.icns,icon.ico,StoreLogo.png,Square*Logo.png}
  find "${pkgdir}" -type d -exec chmod 755 {} +
  install -Dm644 "${_pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

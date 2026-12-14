# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=imza-bin
pkgver=0.8.3
pkgrel=1
pkgdesc="Model-agnostic terminal coding agent"
arch=('x86_64' 'aarch64')
url="https://github.com/umutsevdi/imza"
license=('GPL-3.0-only')
depends=('curl' 'glib2' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libsecret')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/umutsevdi/imza/v${pkgver}/LICENSE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.deb::${_dl}/imza-${pkgver}-linux-x64.deb")
source_aarch64=("${pkgname}-${pkgver}-aarch64.deb::${_dl}/imza-${pkgver}-linux-arm64.deb")
noextract=("${pkgname}-${pkgver}-x86_64.deb" "${pkgname}-${pkgver}-aarch64.deb")
sha256sums=('35805e210349253055aa9d46b5d4534c5b00b0388a7061c75fc649c79156bcbc')
sha256sums_x86_64=('0de99b949382b8866de1e3af9cfcbcf375a138ae092025a6a5ed57030456ba7e')
sha256sums_aarch64=('6e2c4fdeae52f0d81999d0c570087ed272f475177cb5d91643c1379c50874040')

prepare() {
  mkdir -p deb
  bsdtar -xOf "${pkgname}-${pkgver}-${CARCH}.deb" data.tar.gz | bsdtar -xf - -C deb
}

package() {
  cd deb/usr/local
  install -Dm755 bin/imza -t "${pkgdir}/usr/bin"
  sed '/^Actions=/d;/^#!/d' share/applications/imza.desktop > imza.desktop
  install -Dm644 imza.desktop -t "${pkgdir}/usr/share/applications"
  install -Dm644 share/icons/hicolor/128x128/apps/imza.png -t "${pkgdir}/usr/share/icons/hicolor/128x128/apps"
  install -Dm644 share/doc/imza/README.txt share/doc/imza/skills/imza-docs/CHANGELOG.md -t "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 share/doc/imza/LICENSE.thirdparty.txt -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=imza-bin
pkgver=0.8.1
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
sha256sums_x86_64=('6b1fc3dc0cef7062013e130e4f895ffea3d00b2055620a111a39cf1fbf12c059')
sha256sums_aarch64=('547bd6e6e9c2dba67d290fadfbc435ae168d8ad7781b6697e02abde35497d401')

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

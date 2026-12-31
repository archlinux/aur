# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl-plasma
pkgver=1.1.4
pkgrel=1
pkgdesc='Vendor-agnostic KDE Plasma 6 audio volume, mixer, and open-audioctl device widget'
arch=('any')
url='https://github.com/open-audioctl/ui-plasma'
license=('LicenseRef-MITNC-1.1')
depends=('plasma-workspace' 'plasma-pa' 'kpackage' 'ki18n' 'qt6-declarative')
makedepends=('python' 'kpackage' 'ki18n' 'qt6-declarative')
optdepends=('open-audioctl: audio device management daemon and CLI')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/ui-plasma/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('9eca7b98641b9dee88dfb6e077e9d45fe619cb46b7ecb5de9a85a0d429c4139e')

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  python3 -m json.tool plasmoid/metadata.json >/dev/null
  kpackagetool6 --type Plasma/Applet --appstream-metainfo plasmoid >/dev/null
  if [[ -x /usr/lib/qt6/bin/qmltestrunner ]]; then
    QT_QPA_PLATFORM=offscreen /usr/lib/qt6/bin/qmltestrunner -input plasmoid/tests
  fi
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  local _dest="${pkgdir}/usr/share/plasma/plasmoids/io.github.open_audioctl.plasma"
  install -Dm644 plasmoid/metadata.json "${_dest}/metadata.json"
  install -Dm644 -t "${_dest}/contents/config" \
    plasmoid/contents/config/config.qml \
    plasmoid/contents/config/main.xml
  install -Dm644 -t "${_dest}/contents/ui" \
    plasmoid/contents/ui/*.qml \
    plasmoid/contents/ui/*.js
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=arcmd-bin
pkgver=1.0.1
pkgrel=1
pkgdesc="Native Markdown editor with a rich-text canvas"
arch=('x86_64' 'aarch64')
url="https://github.com/Ciao1019/ArcMD"
license=('MIT')
depends=('glibc' 'gtk4>=1:4.14' 'hicolor-icon-theme' 'poppler-glib')
optdepends=('gtk4-layer-shell: layer-shell window support on Wayland'
            'libsecret: store credentials in the system keyring')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/arcmd-${pkgver}-linux-amd64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/arcmd-${pkgver}-linux-arm64.tar.gz")
sha256sums_x86_64=('aaf98ca9d381e5a71a0cebbea4f99e40c87d254b1d5337be159ee4a2825d97b5')
sha256sums_aarch64=('dc3737c911342a0dfc883f8a1d4e22dc5f37cc3c6753acbe65345dda1975e028')

package() {
  install -Dm755 "arcmd" "${pkgdir}/usr/bin/arcmd"
  install -Dm644 "arcmd.desktop" -t "${pkgdir}/usr/share/applications"
  install -Dm644 "arcmd.png" -t "${pkgdir}/usr/share/icons/hicolor/512x512@2/apps"
  install -Dm644 "arcmd.xml" -t "${pkgdir}/usr/share/mime/packages"
  install -Dm644 "LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/bot-avatars/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/cra/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/katex/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/kokonutui/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/lobe-streaming/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/mygo-native-ui/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/opensourceui/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/quiet-md/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/textus/LICENSE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "third_party/README.md" -t "${pkgdir}/usr/share/doc/${pkgname}"
}

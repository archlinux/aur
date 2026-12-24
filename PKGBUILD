# Maintainer: Amir Husayn Panahifar <ahp@panahifar.ir>

pkgname=thclaws-bin
pkgver=0.161.0
pkgrel=1
pkgdesc="AI agent harness with GUI, CLI, headless and web modes in one binary"
arch=('x86_64' 'aarch64')
url="https://github.com/thClaws/thClaws"
license=('Apache-2.0')
depends=('cairo' 'dbus' 'gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'libgcc' 'libsoup3' 'wayland' 'webkit2gtk-4.1')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
options=('!debug')
_dl="${url}/releases/download/v${pkgver}"
source=("${pkgname}-${pkgver}-LICENSE::https://raw.githubusercontent.com/thClaws/thClaws/v${pkgver}/LICENSE-APACHE")
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_dl}/thclaws-v${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_dl}/thclaws-v${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('c265d0a2ccf456efbcd66e60e8818e545ec98431362bb1abe21d71741db149d7')
sha256sums_x86_64=('5d2a8fc04d65a880c3469c727e8593231600657239f52cbcf4b44c63137c728c')
sha256sums_aarch64=('9444940fc7a2fc6cfe630c7e0ca230fc13cb8c4f534a07fc006b3f3bfa9f119f')

package() {
  install -Dm755 "thclaws" "${pkgdir}/usr/bin/thclaws"
  install -Dm644 "${srcdir}/${pkgname}-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

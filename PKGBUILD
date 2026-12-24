pkgname=tamery-bin
pkgver=1.0.1
pkgrel=1
pkgdesc="AI-powered tool for working with Postgres, MySQL, MSSQL, ClickHouse and SQLite."
arch=('x86_64')
url="https://tamery.app"
license=('LicenseRef-Proprietary')
depends=(
  'alsa-lib'
  'at-spi2-core'
  'cairo'
  'dbus'
  'expat'
  'gcc-libs'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libcups'
  'libx11'
  'libxcb'
  'libxcomposite'
  'libxdamage'
  'libxext'
  'libxfixes'
  'libxkbcommon'
  'libxrandr'
  'mesa'
  'nspr'
  'nss'
  'pango'
  'systemd-libs'
)
provides=('tamery')
conflicts=('tamery')
options=('!strip' '!emptydirs')
source=('LICENSE')
sha256sums=('6e2b4f63c7804f533a01a4341929a82fc51ca58e843d134f7556c9cfa057a1a3')
sha256sums_x86_64=('79183bce7849ce0b1e5a0fecb8703f88883d5e83055d447471c9aee75544bd58')
source_x86_64=("tamery-${pkgver}.deb::https://download.tamery.app/versions/${pkgver}/linux/deb/x64")

package() {
  bsdtar -xf data.tar.xz -C "${pkgdir}"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s /opt/Tamery/tamery-desktop "${pkgdir}/usr/bin/tamery"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

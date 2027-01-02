# Maintainer: n0vella <n0vella@outlook.com>
pkgname=leno-bin
pkgver=0.1.0
pkgrel=1
pkgdesc="Fast, local-first notes and personal knowledge management app (Rust + SQLite + Tauri)"
arch=('x86_64')
url="https://github.com/n0vella/leno"
license=('AGPL-3.0-or-later')
depends=('webkit2gtk-4.1' 'gtk3' 'libayatana-appindicator' 'openssl' 'hicolor-icon-theme')
optdepends=(
  'libnotify: desktop notifications for scheduled tasks'
  'hunspell: spell checking'
)
provides=('leno')
conflicts=('leno')
options=('!strip')
source_x86_64=("${pkgname}-${pkgver}.deb::https://github.com/n0vella/leno/releases/download/v${pkgver}/Leno_${pkgver}_amd64.deb")
sha256sums_x86_64=('SKIP')

package() {
  local deb_file="${srcdir}/${pkgname}-${pkgver}.deb"
  bsdtar -O -xf "${deb_file}" 'data.tar.*' | bsdtar -C "${pkgdir}" -xf -

  # Ensure standard directory permissions after extracting Debian archive.
  find "${pkgdir}" -type d -exec chmod 755 {} +
}

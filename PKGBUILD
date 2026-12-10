# Maintainer: Samuel Wanjare <wanjare@magpiny.dev>
pkgname=sysinfoviewer-legacy
pkgver=0.3.4
pkgrel=1
pkgdesc="Legacy SysInfoViewer (v0.3.4 archive — superseded by SysMon in the sysinfoviewer package)"
arch=('x86_64' 'aarch64')
url="https://github.com/Magpiny/sysmon/tree/main"
license=('MIT')
options=('!debug')
depends=(
  'wxwidgets-gtk3'
  'curl'
  'alsa-lib'
  'libdrm'
  'hicolor-icon-theme'
)
makedepends=(
  'cmake'
  'gcc'
  'git'
)
optdepends=(
  'upower: Battery vendor, model, serial and accurate time-remaining'
  'pciutils: GPU name detection fallback'
  'lm_sensors: Additional hardware monitoring support'
  'smartmontools: Disk health information'
)
source=("sysinfoviewer-legacy::git+https://github.com/Magpiny/sysmon.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
  cd "${srcdir}/sysinfoviewer-legacy"
  cmake -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build --parallel "$(nproc)"
}

package() {
  cd "${srcdir}/sysinfoviewer-legacy"
  DESTDIR="${pkgdir}" cmake --install build
  if [ -f "sysinfoviewer.png" ]; then
    install -Dm644 "sysinfoviewer.png" \
      "${pkgdir}/usr/share/icons/hicolor/256x256/apps/sysinfoviewer.png"
  fi
  if [ -f "LICENSE" ]; then
    install -Dm644 "LICENSE" \
      "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  fi
}

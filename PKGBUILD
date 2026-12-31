# Maintainer: Aleksandr Ryzhkov <nietonchique@users.noreply.github.com>

pkgname=open-audioctl
pkgver=1.0.0
pkgrel=1
pkgdesc='Vendor-agnostic audio device control daemon and CLI'
arch=('x86_64')
url='https://github.com/open-audioctl/daemon'
license=('LicenseRef-MITNC-1.1')
depends=('bluez' 'dbus' 'gcc-libs' 'glibc' 'libpulse' 'pipewire' 'systemd')
makedepends=('cargo' 'dbus' 'python')
optdepends=(
  'open-audioctl-plasma: KDE Plasma 6 system tray widget'
  'open-audioctl-driver-sony: Sony WH-1000XM6 driver'
  'open-audioctl-driver-technics: Technics EAH-AZ100 driver'
  'open-audioctl-driver-razer: Razer Hammerhead V3 HyperSpeed driver'
  'open-audioctl-driver-soundcore: Soundcore VR P10 diagnostic driver'
)
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/open-audioctl/daemon/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('04724983c4bca1924962cc6a62e6d8f3d5727312f40ec3e970f9c6b288750cbb')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  cargo build --frozen --release
}

check() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  cargo test --frozen
}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  install -Dm755 target/release/open-audioctl "${pkgdir}/usr/bin/open-audioctl"
  install -Dm755 target/release/open-audioctld "${pkgdir}/usr/bin/open-audioctld"
  install -Dm644 data/open-audioctld.service "${pkgdir}/usr/lib/systemd/user/open-audioctld.service"
  install -Dm644 data/io.github.open_audioctl.Daemon.service "${pkgdir}/usr/share/dbus-1/services/io.github.open_audioctl.Daemon.service"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/open-audioctl/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/open-audioctl/LICENSE"
}

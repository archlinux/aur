# Maintainer: TheAssFoundation <https://github.com/TheAssFoundation/mesmer-monitor/issues>
# Mesmer Monitor: a system monitor in the colours of the desktop (GTK4, libadwaita). Works on any desktop; made for
# Mesmerize, whose package (mesmerize-desktop-bin) will bring it along from its next release on.
# The Programs page is built on code from cosmic-monitor (GPL-3.0-only, System76 and contributors), credited in NOTICE.
# Written with AI assistance (Claude).
pkgname=mesmer-monitor
pkgver=0.6.3
pkgrel=1
pkgdesc='System monitor in the colours of your desktop: programs, processor, graphics, memory, drives, network and every sensor'
arch=(x86_64)
url='https://github.com/TheAssFoundation/mesmer-monitor'
license=(GPL-3.0-only)
depends=(glib2 glibc gtk4 graphene hwdata libadwaita libgcc pango polkit)
makedepends=(cargo git glib2-devel)
checkdepends=(desktop-file-utils)
optdepends=('zensmu: limits, currents, voltages and memory timings on AMD Ryzen')
options=(!lto !debug)
_commit=bcb0c366ef62169b9a75a89ec960af5ea09d5d52
source=("mesmer-monitor::git+$url.git#commit=$_commit")
sha256sums=(SKIP)

prepare() {
  cd mesmer-monitor
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/^host: //p')"
}
build() {
  cd mesmer-monitor
  CARGO_TARGET_DIR=$srcdir/target make CARGOFLAGS=--offline
}
check() {
  cd mesmer-monitor
  CARGO_TARGET_DIR=$srcdir/target make test CARGOFLAGS=--offline
  desktop-file-validate data/org.mesmerize.Monitor.desktop
}
package() {
  cd mesmer-monitor
  CARGO_TARGET_DIR=$srcdir/target make install DESTDIR="$pkgdir" PREFIX=/usr
}

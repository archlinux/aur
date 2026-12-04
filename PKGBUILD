# Maintainer: Remy Huang <me@remya.top>
pkgname=remya-core
pkgdesc="Shared Remya daemon, updater and CLI"
_app_id=remya_core
_upstream_ver=0.4.0
pkgver=0.4.0
pkgrel=1
arch=('x86_64')
url="https://github.com/remyhuang03/remya-core"
license=('LicenseRef-PolyForm-Noncommercial-1.0.0')
depends=(
  'networkmanager'
  'bluez'
  'libpulse'
  'ddcutil'
  'pipewire'
  'gstreamer'
  'gst-plugins-base-libs'
  'polkit'
  'pacman-contrib'
  'sqlite'
  'fontconfig'
  'glibc'
  'gcc-libs'
)
options=('!strip')
install=remya-core.install

package() {
  cd "${srcdir}/${_srcdir}"

  install -d "${pkgdir}/usr/lib/remya-core" "${pkgdir}/usr/bin"
  install -m755 target/release/{remyad,remya-core-update,remya} "${pkgdir}/usr/lib/remya-core/"
  ln -s /usr/lib/remya-core/remya "${pkgdir}/usr/bin/remya"
  install -Dm644 packaging/50-top.remya.core.update.rules "${pkgdir}/usr/share/polkit-1/rules.d/50-top.remya.core.update.rules"

  install -Dm644 packaging/top.remya.Core1.service "${pkgdir}/usr/share/dbus-1/services/top.remya.Core1.service"
  sed -i 's|@REMYAD@|/usr/lib/remya-core/remyad|' "${pkgdir}/usr/share/dbus-1/services/top.remya.Core1.service"
  install -d "${pkgdir}/usr/lib/systemd/user"
  cat > "${pkgdir}/usr/lib/systemd/user/top.remya.core.service" << 'EOF'
[Unit]
Description=Remya Core service
PartOf=graphical-session.target
After=graphical-session.target

[Service]
Type=dbus
BusName=top.remya.Core1
ExecStart=/usr/lib/remya-core/remyad
Restart=on-failure

[Install]
WantedBy=graphical-session.target
EOF

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 assets/licenses/rust-dependencies.txt "${pkgdir}/usr/share/licenses/${pkgname}/rust-dependencies.txt"
}

makedepends=(
  'clang'
  'cmake'
  'fvm'
  'ninja'
  'python'
  'rust'
)
conflicts=('remya-core-bin' 'remya-core-git')
source=("remya-core-${_upstream_ver}.tar.gz::${url}/archive/refs/tags/v${_upstream_ver}.tar.gz")
sha256sums=('a7420a00484fb2ebf520b9e09d6c4cd009866b2946213116ce3a182ca132f827')
_srcdir="remya-core-${_upstream_ver}"

build() {
  cd "${srcdir}/remya-core-${_upstream_ver}"
  fvm install
  cargo build --locked --release -p remya_service -p remya_updates
  (cd packages/remya_client && fvm dart pub get --enforce-lockfile)
  (cd tool && fvm dart pub get --enforce-lockfile)
  fvm dart compile exe tool/remya_cli.dart -o target/release/remya
}

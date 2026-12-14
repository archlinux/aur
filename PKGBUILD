# Maintainer: Remy Huang <me@remya.top>
pkgname=remya-core-git
pkgdesc="Shared Remya daemon, updater and CLI (git)"
_app_id=remya_core
_upstream_ver=0.5.0-dev.20261214.0
pkgver=0.5.0_dev.20261214.0.r184.g2a0cbac
pkgrel=1
arch=('x86_64')
url="https://github.com/remya-apps/remya-core"
license=('LicenseRef-PolyForm-Noncommercial-1.0.0')
depends=(
  'glib2'
  'libpipewire'
  'libxkbcommon'
  'systemd-libs'
  'xdg-utils'
  'libpulse'
  'pipewire'
  'polkit'
  'pacman-contrib'
  'sqlite'
  'fontconfig'
  'glibc'
  'gcc-libs'
)
optdepends=(
  'networkmanager: network settings'
  'bluez: Bluetooth settings'
  'ddcutil: external monitor brightness'
  'cups: printer and queue management'
  'libfido2: security key management'
  'libsecret: Google and AI credential storage through secret-tool'
  'desktop-file-utils: refresh AppImage desktop entries'
  'fish: validate persistent appearance settings'
  'lua: validate Hyprland Lua settings'
  'hyprland: compositor settings and window control'
  'hypridle: idle timeouts'
  'hyprsunset: night light'
  'hyprpaper: image wallpapers'
  'mpvpaper: video wallpapers'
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
  'git'
  'ninja'
  'python'
  'rustup'
)
provides=("remya-core=${pkgver}")
conflicts=('remya-core' 'remya-core-bin')
options+=('!lto')
source=("git+${url}.git")
sha256sums=('SKIP')
_srcdir="remya-core"

pkgver() {
  cd "${srcdir}/remya-core"
  local ver
  ver=$(sed -n 's/^version:[[:space:]]*//p' packages/remya_client/pubspec.yaml | head -n1 | tr '-' '_')
  printf "%s.r%s.g%s" "${ver}" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "${srcdir}/remya-core"
  fvm install
  cargo build --locked --release -p remya_service -p remya_updates
  (cd packages/remya_client && fvm dart pub get --enforce-lockfile)
  (cd tool && fvm dart pub get --enforce-lockfile)
  fvm dart compile exe tool/remya_cli.dart -o target/release/remya
}

# Maintainer: Remy Huang <me@remya.top>
pkgname=remya-core-bin
pkgdesc="Shared Remya daemon, updater and CLI"
_app_id=remya_core
_upstream_ver=0.6.0
pkgver=0.6.0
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
  'iio-sensor-proxy: ambient light sensor for automatic brightness'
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

provides=("remya-core=${pkgver}")
conflicts=('remya-core' 'remya-core-git')
source=("${_app_id}-${_upstream_ver}-linux-x86_64.tar.zst::${url}/releases/download/v${_upstream_ver}/${_app_id}-${_upstream_ver}-linux-x86_64.tar.zst")
sha256sums=('0d9f0359a4e4f77bcbc5c756215a574f830e0c05da7340625230b92db49802b1')
_srcdir="${_app_id}-${_upstream_ver}-linux-x86_64"

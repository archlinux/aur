# Maintainer: Igor Kalicinski <igorkalicinski@gmail.com>
# Updated by .github/workflows/release.yml: pkgver and sha256sums are filled in per release.
pkgname=cinna-bar
pkgver=0.1.1
pkgrel=1
pkgdesc="A Quickshell bar for Hyprland"
arch=('any')
url="https://github.com/hoxton314/cinna-bar"
license=('MIT')
depends=(
  'bash'
  'hyprland'
  'iproute2'
  'python'
  'python-dbus'
  'python-gobject'
  'quickshell'
  'systemd'
  'ttf-jetbrains-mono-nerd'
)
optdepends=(
  'bluetui: opened from the Bluetooth panel'
  'bluez: Bluetooth module and device batteries'
  'btop: opened from the CPU and memory module'
  'ddcutil: monitor brightness'
  'gamemode: game detection'
  'iw: Wi-Fi name and signal'
  'iwd: Wi-Fi panel'
  'libnotify: low battery and drive messages'
  'libpulse: routing of single audio streams'
  'mako: quiet mode'
  'mangohud: performance overlay switch'
  'nvidia-utils: NVIDIA GPU module'
  'nvtop: opened from the GPU module'
  'power-profiles-daemon: power profile module'
  'tailscale: Tailscale switch in the network panel'
  'udisks2: drives and removable media'
  'uv: public holidays and calendar events'
)
source=("${pkgname}-${pkgver}.tar.gz::${url}/releases/download/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('f21ab566c2dbcdf74034acabe7b8a081916af60f1caacd5a523f7937f57eec7e')

package() {
  cd "${pkgname}-${pkgver}"
  install -Dm755 bin/cinna-bar -t "$pkgdir/usr/bin"
  install -d "$pkgdir/usr/share/cinna-bar"
  cp -r --no-preserve=ownership shell/. "$pkgdir/usr/share/cinna-bar"
  install -Dm644 examples/* -t "$pkgdir/usr/share/doc/cinna-bar/examples"
  install -Dm644 README.md docs/configuration.md -t "$pkgdir/usr/share/doc/cinna-bar"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/cinna-bar"
}

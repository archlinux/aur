# Maintainer: Igor Kalicinski <igorkalicinski@gmail.com>
# Updated by .github/workflows/release.yml: pkgver and sha256sums are filled in per release.
pkgname=openmasterhub-bin
pkgver=2.11.0
pkgrel=1
pkgdesc="Service and desktop app for the Cooler Master MasterHUB modular controller"
arch=('x86_64')
url="https://github.com/hoxton314/openmasterhub"
license=('MIT')
depends=('webkit2gtk-4.1' 'gtk3' 'glibc' 'gcc-libs' 'systemd')
optdepends=(
  'libayatana-appindicator: tray icon and close-to-tray'
  'gtk-layer-shell: switch toast on Wayland (Hyprland, Sway, KDE)'
  'wireplumber: volume widget and volume actions (wpctl)'
  'nvidia-utils: NVIDIA GPU usage/temperature widgets'
  'curl: cover art for the now-playing widget'
  'hyprland: switch profiles by focused application'
  'grim: WoW game mode live readouts (Hyprland)'
)
provides=('openmasterhub')
conflicts=('openmasterhub' 'openmasterhub-git')
install=openmasterhub.install
source=("openmasterhub-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/openmasterhub-${pkgver}-x86_64.tar.gz")
sha256sums=('7c7766baa2c803ec316ebe835721a4d3deb7d7e743fb55f6052bfe974d0ef990')

package() {
  cd "openmasterhub-${pkgver}-x86_64"
  install -Dm755 masterhubd "$pkgdir/usr/bin/masterhubd"
  install -Dm755 openmasterhub "$pkgdir/usr/bin/openmasterhub"
  install -Dm755 masterhub-games "$pkgdir/usr/bin/masterhub-games"
  install -Dm644 70-masterhub.rules "$pkgdir/usr/lib/udev/rules.d/70-masterhub.rules"
  install -Dm644 masterhubd.service "$pkgdir/usr/lib/systemd/user/masterhubd.service"
  install -Dm644 masterhub-games.service "$pkgdir/usr/lib/systemd/user/masterhub-games.service"
  install -Dm644 org.openmasterhub.OpenMasterHub.desktop "$pkgdir/usr/share/applications/org.openmasterhub.OpenMasterHub.desktop"
  for size in 32 64 128 256 512; do
    install -Dm644 "icons/${size}.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/openmasterhub.png"
  done
  install -Dm644 config.toml "$pkgdir/usr/share/doc/openmasterhub/config.example.toml"
  install -Dm644 README.md "$pkgdir/usr/share/doc/openmasterhub/README.md"
  install -Dm644 GAME_MODES.md "$pkgdir/usr/share/doc/openmasterhub/GAME_MODES.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# Maintainer: Grimsace <grimsace@proton.me>

pkgname=porthole-bin
pkgver=4.0.0
pkgrel=1
pkgdesc='Play multiplayer games with friends without port forwarding'
arch=('x86_64')
url='https://github.com/SeStudio/porthole'
license=('GPL-3.0-or-later AND LicenseRef-Porthole-Assets')
depends=(
  'glibc'
  'hicolor-icon-theme'
  'libglvnd'
  'libx11'
  'libxcb'
  'libxcursor'
  'libxi'
  'libxkbcommon'
  'libxkbcommon-x11'
  'sh'
  'vulkan-icd-loader'
  'wayland'
)
optdepends=(
  'polkit: administrator prompts for Virtual LAN and firewall rules'
  'steam: connect through the Steam client'
  'steamcmd: Steam runtime for use without the Steam client'
)
provides=("porthole=$pkgver")
conflicts=('porthole')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/porthole-$pkgver-linux-x86_64.zip")
sha256sums=('fdfb46a68ec8664fcaf67b78218ef9c5a270ba4f5f2c189eb8156b2627193410')

package() {
  local appdir="$pkgdir/opt/porthole"
  local licdir="$pkgdir/usr/share/licenses/$pkgname"

  # .porthole-portable is left out on purpose: it turns on the built-in updater,
  # which would write to files owned by pacman.
  install -d "$appdir"
  cp -r --no-preserve=ownership addons controllers linux-x86_64 "$appdir/"
  install -Dm755 -t "$appdir" porthole porthole-firewall.sh install-steam-runtime.sh
  install -Dm644 -t "$appdir" porthole_actions.vdf third-party-licenses.txt

  # The launcher follows this link back to /opt/porthole
  install -d "$pkgdir/usr/bin"
  ln -s /opt/porthole/porthole "$pkgdir/usr/bin/porthole"

  install -Dm644 -t "$pkgdir/usr/share/applications" org.sestudio.porthole.desktop
  install -Dm644 porthole.png \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/org.sestudio.porthole.png"

  install -Dm644 -t "$licdir" LICENSE LICENSE-ASSETS
  ln -s /opt/porthole/third-party-licenses.txt "$licdir/third-party-licenses.txt"
}

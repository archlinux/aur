# Maintainer: LandRiders7th <LandRiders7th@users.noreply.github.com>

pkgname=rosark
pkgver=0.214.45.r62.g757d902
pkgrel=1
pkgdesc="Local AI desktop control center with chat, tools, VRM avatars and OBS output"
arch=('any')
url="https://github.com/LandRiders7th/Rosark"
license=('MIT')
depends=(
  'python'
  'python-gobject'
  'gtk4'
  'libadwaita'
  'python-cairo'
  'gtk3'
  'electron'
  'pyside6'
  'qt6-svg'
  'bash'
  'jq'
  'curl'
  'xdg-utils'
)
optdepends=(
  'pciutils: GPU detection for Model tuning'
  'gstreamer: PipeWire/Spout2 output for OBS'
  'pipewire: PipeWire/Spout2 output for OBS'
  'xdotool: desktop avatar window layering'
  'ffmpeg: voice playback (ffplay)'
  'ripgrep: fast file search'
)
source=("$pkgname::git+https://github.com/LandRiders7th/Rosark.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "$srcdir/$pkgname"
  local base
  base="$(head -n1 VERSION 2>/dev/null | tr -d '[:space:]')"
  printf '%s.r%s.g%s' "${base:-1.0}" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  cd "$srcdir/$pkgname"
  install -d "$pkgdir/usr/share/rosark"
  cp -a VERSION src share docs THIRD_PARTY_NOTICES.md "$pkgdir/usr/share/rosark/"
  find "$pkgdir/usr/share/rosark" -type d -name '__pycache__' -prune -exec rm -rf {} +
  find "$pkgdir/usr/share/rosark" -type f -name '*.pyc' -delete

  install -d "$pkgdir/usr/bin"
  ln -s /usr/share/rosark/src/rosark/rosark "$pkgdir/usr/bin/rosark"
  ln -s /usr/share/rosark/src/rosark-gtk/rosark-gtk "$pkgdir/usr/bin/rosark-gtk"
  ln -s /usr/share/rosark/src/rosark-qt/rosark-qt "$pkgdir/usr/bin/rosark-qt"
  ln -s /usr/share/rosark/src/rosark-tray/rosark-tray "$pkgdir/usr/bin/rosark-tray"

  install -d "$pkgdir/usr/share/applications"
  install -m644 share/applications/*.desktop "$pkgdir/usr/share/applications/"

  install -d "$pkgdir/usr/share/icons"
  cp -a share/icons/hicolor "$pkgdir/usr/share/icons/"

  install -Dm644 THIRD_PARTY_NOTICES.md \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
}

# Maintainer: Federico Paolini <nightranger7@gmail.com>

pkgname=wallcycle-git
pkgver=r75.2362c4d
pkgrel=1
pkgdesc="Cross-platform wallpaper slideshow with real-time clock overlay,BT.709 luminance filter and OpenGL transition (included shell extension for Gnome/mutter)"
arch=('x86_64' 'aarch64')
url="https://github.com/nightranger73/WallCycle"
license=('Apache-2.0')
depends=('curl' 'qt6pas')
makedepends=('git' 'fpc' 'lazarus-qt6')
optdepends=(
  'awww: Wayland wallpaper backend for Niri, Umbriel, Hyprland and generic Wayland'
  'hyprpaper: native wallpaper daemon for Hyprland'
  'sway: Sway wallpaper support via swaymsg'
  'feh: X11 wallpaper backend for i3/Openbox/BSPWM'
  'nitrogen: X11 wallpaper backend fallback'
)
provides=('wallcycle')
conflicts=('wallcycle')
source=(
  "wallcycle::git+https://github.com/nightranger73/WallCycle.git"
  "luipack::git+https://github.com/blikblum/luipack.git"
)
sha256sums=('SKIP' 'SKIP')

pkgver() {
  cd "$srcdir/wallcycle"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  local lazcfg="$srcdir/lazarus-cfg"
  mkdir -p "$lazcfg"

  # 1. Compila e registra il pacchetto TUniqueInstance per Qt6
  lazbuild --pcp="$lazcfg" --lazarusdir=/usr/lib/lazarus --widgetset=qt6 \
    "$srcdir/luipack/uniqueinstance/uniqueinstance_package.lpk"

  # 2. Compila il progetto principale direttamente con widgetset Qt6 in modalità Release
  cd "$srcdir/wallcycle"
  lazbuild --pcp="$lazcfg" --lazarusdir=/usr/lib/lazarus --widgetset=qt6 \
    --build-mode=Release -B WallCycle.lpi
}

package() {
  cd "$srcdir/wallcycle"
  install -Dm755 "bin/WallCycle" "$pkgdir/usr/bin/wallcycle"
  install -Dm755 "linux-screensaver/wallcycle-screensaver-idle.sh" "$pkgdir/usr/bin/wallcycle-screensaver-idle"
  install -Dm644 "wallcycle.desktop" "$pkgdir/usr/share/applications/wallcycle.desktop"
  install -Dm644 "linux-screensaver/wallcycle-screensaver.desktop" "$pkgdir/usr/share/applications/screensavers/wallcycle-screensaver.desktop"
  install -Dm644 "linux-screensaver/wallcycle.xml" "$pkgdir/usr/share/xscreensaver/config/wallcycle.xml"
  install -Dm644 "wallcycle.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/wallcycle.png"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 "gnome-extension/wallcycle@nightranger73.github.io/metadata.json" \
    "$pkgdir/usr/share/gnome-shell/extensions/wallcycle@nightranger73.github.io/metadata.json"
  install -Dm644 "gnome-extension/wallcycle@nightranger73.github.io/extension.js" \
    "$pkgdir/usr/share/gnome-shell/extensions/wallcycle@nightranger73.github.io/extension.js"
}

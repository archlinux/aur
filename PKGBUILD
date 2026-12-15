# Maintainer: Federico Paolini <nightranger7@gmail.com>

_pkgname=wallcycle
pkgname="${_pkgname}-git"
pkgver=1.0.0.r78.g745bdf9
pkgrel=1
pkgdesc="Wallpaper slideshow with real-time clock overlay, GLSL shaders, and screensaver"
arch=('x86_64' 'aarch64')
url="https://github.com/nightranger73/WallCycle"
license=('Apache-2.0')
depends=('curl' 'qt6pas' 'hicolor-icon-theme')
makedepends=('git' 'fpc' 'lazarus-qt6')
optdepends=(
  'awww: Wayland wallpaper backend for Niri, Umbriel, Hyprland and generic Wayland'
  'hyprpaper: native wallpaper daemon for Hyprland'
  'sway: Sway wallpaper support via swaymsg'
  'feh: X11 wallpaper backend for i3/Openbox/BSPWM'
  'nitrogen: X11 wallpaper backend fallback'
  'xscreensaver: native X11 screensaver backend integration'
  'swayidle: Wayland idle monitor for screensaver mode (Niri/Sway/Umbriel)'
  'hypridle: Hyprland idle monitor for screensaver mode'
  'libxss: X11 idle detection for screensaver overlay mode'
  'xprintidle: fallback X11 idle timer for screensaver overlay mode'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!debug')
source=(
  "$_pkgname::git+https://github.com/nightranger73/WallCycle.git"
  "luipack::git+https://github.com/blikblum/luipack.git"
)
sha256sums=('SKIP' 'SKIP')

pkgver() {
  cd "$srcdir/$_pkgname"
  local tag count rev
  tag="$(git describe --tags --abbrev=0 2>/dev/null | sed 's/^v//;s/-/./g' || true)"
  count="$(git rev-list --count HEAD)"
  rev="$(git rev-parse --short=7 HEAD)"
  if [[ -n "$tag" ]]; then
    printf "%s.r%s.g%s" "$tag" "$count" "$rev"
  else
    printf "r%s.g%s" "$count" "$rev"
  fi
}

build() {
  local lazcfg="$srcdir/lazarus-cfg"
  mkdir -p "$lazcfg"

  # 1. Build and register TUniqueInstance package for Qt6
  lazbuild --pcp="$lazcfg" --lazarusdir=/usr/lib/lazarus --widgetset=qt6 \
    "$srcdir/luipack/uniqueinstance/uniqueinstance_package.lpk"

  # 2. Inject git pkgver into version.inc and build WallCycle (Qt6 Release)
  cd "$srcdir/$_pkgname"
  printf "APP_VERSION = '%s';\nAPP_BUILD_CHANNEL = 'aur-git';\n" "$pkgver" > version.inc
  lazbuild --pcp="$lazcfg" --lazarusdir=/usr/lib/lazarus --widgetset=qt6 \
    --build-mode=Release -B WallCycle.lpi
}

package() {
  cd "$srcdir/$_pkgname"
  install -Dm755 "bin/WallCycle" "$pkgdir/usr/bin/$_pkgname"
  install -Dm755 "linux-screensaver/wallcycle-screensaver-idle.sh" "$pkgdir/usr/bin/wallcycle-screensaver-idle"
  install -Dm644 "wallcycle.desktop" "$pkgdir/usr/share/applications/wallcycle.desktop"
  install -Dm644 "linux-screensaver/wallcycle-screensaver.desktop" "$pkgdir/usr/share/applications/screensavers/wallcycle-screensaver.desktop"
  install -Dm644 "linux-screensaver/wallcycle.xml" "$pkgdir/usr/share/xscreensaver/config/wallcycle.xml"
  install -Dm644 "wallcycle.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/wallcycle.png"
  install -Dm644 "README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -dm755 "$pkgdir/usr/share/wallcycle"
  printf '%s\naur-git\n' "$pkgver" > "$pkgdir/usr/share/wallcycle/VERSION"
  chmod 644 "$pkgdir/usr/share/wallcycle/VERSION"
  if [[ -f "LICENSE" ]]; then
    install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi
  install -Dm644 "gnome-extension/wallcycle@nightranger73.github.io/metadata.json" \
    "$pkgdir/usr/share/gnome-shell/extensions/wallcycle@nightranger73.github.io/metadata.json"
  install -Dm644 "gnome-extension/wallcycle@nightranger73.github.io/extension.js" \
    "$pkgdir/usr/share/gnome-shell/extensions/wallcycle@nightranger73.github.io/extension.js"
}


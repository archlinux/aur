# Maintainer: dimflix <dimflix.official@gmail.com>
pkgname=mewline-qs
pkgver=2.10.0
pkgrel=1
pkgdesc="Quickshell shell for Hyprland, niri and bspwm — bar, widgets and menus (successor of mewline)"
arch=('any')
url="https://github.com/meowrch/mewline-qs"
license=('GPL-3.0-only')
depends=('quickshell')
optdepends=(
  'python: runtime helpers, including optional Hyprbars build/load and peripheral battery polling'
  'git: fetch the pinned Hyprbars source for optional Hyprland Desktop Mode'
  'gcc: C++ compiler for the optional Hyprbars build'
  'make: build the optional Hyprbars plugin'
  'pkgconf: find matching Hyprland and Lua headers for the optional Hyprbars build'
  'lua: development headers for the optional Hyprbars build'
  'python-dbus: Bluetooth battery levels via BlueZ Battery1'
  'bspwm: X11 window management (required on bspwm)'
  'sxhkd: X11 hotkey daemon for the widget binds (required on bspwm)'
  'picom: X11 compositor (required on bspwm: corners, blur, animations)'
  'xdotool: X11 window tagging and keyboard handover (required on bspwm)'
  'xorg-xrandr: monitor refresh detection on X11'
  'xorg-xprop: window enumeration for the bspwm autostart module'
  'xorg-xdpyinfo: screen size detection in the bspwm autostart module'
  'feh: X11 wallpaper setting'
  'hyprland: Wayland window management (required on Hyprland)'
  'cava: audio visualizer for the music widget'
  'cliphist: clipboard history'
  'wl-clipboard: read and copy clipboard items and emoji on Wayland'
  'xclip: copy emoji on X11'
  'awww: apply wallpapers on Wayland'
  'brightnessctl: brightness control'
  'grim: screenshots'
  'slurp: screenshot region selection'
  'maim: X11 screenshots'
  'slop: screen-recording region selection (X11)'
  'satty: screenshot annotation and editing'
  'wf-recorder: Wayland screen recording'
  'ffmpeg: screen recording (x11grab on X11)'
  'pawlette: palette/theme engine the shell follows live'
)
install=mewline-qs.install
source=("$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('6fb03f6e518ff7284f17372999dae782ab5e3d684609b50728a38c98b1fadc92')

package() {
  cd "$srcdir/mewline-qs-$pkgver"

  # The shell is self-contained: config/quickshell carries the QML tree,
  # assets and every runtime helper script. Launch it with:
  #   quickshell -p /usr/share/mewline-qs/quickshell
  install -dm755 "$pkgdir/usr/share/mewline-qs"
  cp -r config/quickshell "$pkgdir/usr/share/mewline-qs/quickshell"

  # bspwm integration: autostart module (window tagging + keyboard
  # handover), picom rules and the sxhkdrc fragment.
  cp -r config/bspwm "$pkgdir/usr/share/mewline-qs/bspwm"

  # Hyprland integration is opt-in; do not build or load a plugin on install.
  local integration="$pkgdir/usr/share/mewline-qs/hyprland"
  install -Dm644 config/hyprland/desktop-mode.lua "$integration/desktop-mode.lua"
  install -Dm755 config/hyprland/mewline-hyprbars "$integration/mewline-hyprbars"

  install -Dm644 README.md "$pkgdir/usr/share/doc/mewline-qs/README.md"
  install -Dm644 docs/hyprland-desktop-mode.md "$pkgdir/usr/share/doc/mewline-qs/docs/hyprland-desktop-mode.md"
  install -Dm644 LICENSE "$pkgdir/usr/share/doc/mewline-qs/LICENSE"
}

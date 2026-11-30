# Maintainer: MEKCCK <139054456+MEKCCK@users.noreply.github.com>

# niri-elite-bin installs the prebuilt niri from the GitHub release assets of
# the niri-elite repository. Use niri-elite-git to build from source.
#
# It installs the same `niri` binary and session files as the `niri` package, so
# it conflicts with it (and with `niri-git`/`niri-elite-git`). Anything
# depending on `niri` is satisfied through `provides`.

pkgname=niri-elite-bin
pkgver=26.04.elite.1
pkgrel=1
pkgdesc="Scrollable-tiling Wayland compositor (fork: grid overview, liquid glass, built-in portal; prebuilt)"
arch=(x86_64)
url="https://github.com/MEKCCK/niri-elite"
license=(GPL-3.0-or-later)
depends=(
  cairo
  glib2
  libdisplay-info
  libinput
  libpipewire
  libxkbcommon
  mesa
  pango
  pixman
  seatd
  systemd-libs
)
optdepends=(
  'xwayland-satellite: run X11 applications'
  'xdg-desktop-portal: portal broker for the built-in ScreenCast/Screenshot backend'
  'xdg-desktop-portal-gtk: fallback portal for file chooser and friends'
  'oo7-portal: implements the Secret portal'
  'kitty: GPU-accelerated terminal emulator'
  'fuzzel: application launcher'
  'mako: notification daemon'
  'swaybg: wallpaper tool'
  'swaylock: screen locker'
  'polkit-gnome: authentication agent for privileged applications'
)
provides=("niri=$pkgver" wayland-compositor)
conflicts=(niri niri-git niri-elite-git)
# Keep debug info: niri needs readable backtraces for crash reports, and the
# release profile only emits line tables, so stripping would leave `niri panic`
# useless.
options=(!strip)

_tag=v26.04-elite.1
_root=niri-elite-${_tag#v}-x86_64
source=("$_root.tar.zst::${url}/releases/download/${_tag}/${_root}.tar.zst")
sha256sums=('3ef413fec32e685a4db7d2acfdb3c8b1b668fb8b8c161a49eda2a4de63ad30b1')

package() {
  # The tarball is an install tree with usr/, including completions, the
  # portal files, systemd user units, docs and the license.
  cp -a "$srcdir/$_root/usr" "$pkgdir/"
}

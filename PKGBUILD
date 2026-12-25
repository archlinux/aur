# Maintainer: Dustin Pilgrim <dustin.pilgrim1997@gmail.com>
#
# Metapackage: pulls in the full Halley Wayland desktop stack.
# Installs the compositor and the native portal backend.
# `halley` is satisfied by either the stable `halley` or `halley-git` package
# (halley-git provides=halley).

pkgname=halley-full
pkgver=0.10.1
pkgrel=1
pkgdesc="Metapackage: the full Halley Wayland desktop (compositor and portal)"
arch=('any')
url="https://github.com/saltnpepper97/halley"
license=('GPL-3.0-only')
depends=(
  'halley'
  'xdg-desktop-portal-halley'
)
optdepends=(
  'xorg-xwayland: X11 application support'
  'xdg-desktop-portal-gtk: fallback backend for common file/dialog portals'
  'fuzzel: the default launcher'
  'ghostty: terminal for the default-terminal binding'
  'kitty: terminal for the default-terminal binding'
  'foot: terminal for the default-terminal binding'
  'wezterm: terminal for the default-terminal binding'
  'alacritty: terminal for the default-terminal binding'
  'wireplumber: provides wpctl for default media-key bindings'
)

package() {
  :
}

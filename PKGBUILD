pkgname=gnome-shell-extension-window-resizer-git
pkgver=4.r0.gfce6c7d
pkgrel=1
pkgdesc="Resize the focused window to predefined sizes using keyboard shortcuts (git version)"
arch=('any')
url="https://github.com/JavierMonton/gnome-window-resizer"
license=('GPL-3.0-only')
depends=('gnome-shell' 'gjs' 'glib2' 'mutter' 'gtk4' 'libadwaita')
makedepends=('git')
provides=("${pkgname%-git}=${pkgver}")
conflicts=("${pkgname%-git}")
_uuid='gnome-window-resizer@javiermonton.github.io'
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd gnome-window-resizer
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

package() {
  local extension_dir="${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"

  cd gnome-window-resizer
  install -Dm644 src/extension.js src/prefs.js metadata.json -t "${extension_dir}/"
  install -Dm644 schemas/*.gschema.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"
}

pkgname=gnome-shell-extension-symmetric-resize-git
pkgver=1.1.0.r0.g1b6baae
pkgrel=1
pkgdesc="Resize GNOME windows from the center or with a fixed aspect ratio (git version)"
arch=('any')
url="https://github.com/madmoh/gnome-shell-extension-symmetric-resize"
license=('MIT')
depends=('gnome-shell' 'gjs' 'gtk4' 'libadwaita')
provides=("gnome-shell-extension-symmetric-resize=${pkgver}")
conflicts=('gnome-shell-extension-symmetric-resize')
_uuid='symmetric-resize@madmoh.github.io'
makedepends=('git')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd gnome-shell-extension-symmetric-resize
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

package() {
  local extension_dir="${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"

  cd gnome-shell-extension-symmetric-resize
  install -Dm644 src/*.js src/metadata.json -t "${extension_dir}/"
  install -Dm644 src/schemas/*.gschema.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

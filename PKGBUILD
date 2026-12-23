pkgname=gnome-shell-extension-super-key-git
pkgver=11.r2.g80f92c1
pkgrel=1
pkgdesc="Binds the Super key to a chosen command (git version)"
arch=('any')
url="https://github.com/Tommimon/super-key"
license=('GPL-3.0-only')
depends=('gnome-shell')
provides=("gnome-shell-extension-super-key=${pkgver}")
conflicts=('gnome-shell-extension-super-key')
_uuid='super-key@tommimon.github.com'
makedepends=('git')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd super-key
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

package() {
  local extension_dir="${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"

  cd super-key
  install -Dm644 *.js metadata.json -t "${extension_dir}/"
  install -Dm644 schemas/*.gschema.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"
}

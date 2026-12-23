pkgname=gnome-shell-extension-universal-emoji-chooser-git
pkgver=1.0.1.r0.gb960c90
pkgrel=1
pkgdesc="Open the native GNOME emoji chooser in any application (git version)"
arch=('any')
url="https://github.com/madmoh/gnome-shell-extension-universal-emoji-chooser"
license=('MIT')
depends=('gnome-shell' 'gjs' 'gtk4' 'libadwaita' 'at-spi2-core')
provides=("gnome-shell-extension-universal-emoji-chooser=${pkgver}")
conflicts=('gnome-shell-extension-universal-emoji-chooser')
_uuid='universal-emoji-chooser@madmoh.github.io'
makedepends=('git')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd gnome-shell-extension-universal-emoji-chooser
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

package() {
  local extension_dir="${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"

  cd gnome-shell-extension-universal-emoji-chooser
  install -Dm644 *.js metadata.json -t "${extension_dir}/"
  install -Dm644 schemas/*.gschema.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

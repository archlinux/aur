pkgname=gnome-shell-extension-vicinae-git
pkgver=1.8.2.r2.g9c228a8
pkgrel=1
pkgdesc="Companion GNOME extension for the Vicinae launcher with clipboard monitoring and window management APIs (git version)"
arch=('any')
url="https://github.com/vicinaehq/gnome-extension"
license=('MIT')
depends=('gnome-shell')
provides=("gnome-shell-extension-vicinae=${pkgver}")
conflicts=('gnome-shell-extension-vicinae')
_uuid='vicinae@dagimg-dot'
makedepends=('bun' 'gettext' 'git' 'glib2-devel' 'zip')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd gnome-extension
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

build() {
  cd gnome-extension
  bun install --frozen-lockfile
  bun run build
}

package() {
  local extension_dir="${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"

  cd gnome-extension
  install -d "${extension_dir}"
  cp -r dist/. "${extension_dir}/"
  rm -r "${extension_dir}/schemas"
  install -Dm644 dist/schemas/*.gschema.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

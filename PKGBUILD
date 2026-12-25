pkgname=gnome-shell-extension-window-resizer
pkgver=4
pkgrel=1
pkgdesc="Resize the focused window to predefined sizes using keyboard shortcuts"
arch=('any')
url="https://github.com/JavierMonton/gnome-window-resizer"
license=('GPL-3.0-only')
depends=('gnome-shell' 'gjs' 'glib2' 'mutter' 'gtk4' 'libadwaita')
conflicts=("${pkgname}-git")
_uuid='gnome-window-resizer@javiermonton.github.io'
source=("${url}/releases/download/v${pkgver}/gnome-window-resizer-v${pkgver}.zip")
sha256sums=('2a884d3603217a9db3a74bec17cc08b63f8b585537a58af40a8b0e8243e51308')

package() {
  local extension_dir="${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"

  install -Dm644 extension.js prefs.js metadata.json -t "${extension_dir}/"
  install -Dm644 schemas/*.gschema.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"
}

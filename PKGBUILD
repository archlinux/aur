pkgname=gnome-shell-extension-monitor-brightness-volume
pkgver=13
pkgrel=1
pkgdesc="Brightness and volume control for monitors"
arch=('any')
url="https://extensions.gnome.org/extension/6325/control-monitor-brightness-and-volume-with-ddcutil/"
license=('GPL-2.0-only')
depends=('gnome-shell' 'gjs' 'glib2' 'mutter' 'ddcutil')
_uuid='monitor-brightness-volume@ailin.nemui'
source=("https://cdn.extensions.gnome.org/extension-data/${_uuid/@/}.v${pkgver}.shell-extension.zip")
sha256sums=('584370a48816a5b65054a7995ca0e43f01ba97e533002b5266c5b954307f1f46')

package() {
  local extension_dir="${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"

  install -Dm644 extension.js metadata.json -t "${extension_dir}/"
  install -Dm644 js/*.js -t "${extension_dir}/js/"
  install -Dm644 js/ui/*.js -t "${extension_dir}/js/ui/"
  install -Dm644 schemas/*.gschema.xml -t "${pkgdir}/usr/share/glib-2.0/schemas/"
}

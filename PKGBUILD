pkgname=gnome-shell-extension-vicinae
pkgver=1.8.3
pkgrel=1
pkgdesc="Companion GNOME extension for the Vicinae launcher with clipboard monitoring and window management APIs"
arch=('any')
url="https://github.com/vicinaehq/gnome-extension"
license=('MIT')
depends=('gnome-shell')
conflicts=("${pkgname}-git")
_uuid='vicinae@dagimg-dot'
source=("${url}/releases/download/v${pkgver}/${_uuid}.shell-extension-v${pkgver}.zip")
noextract=("${_uuid}.shell-extension-v${pkgver}.zip")
sha256sums=('ed960181a335eaf67bc497dc52aef399c2c63962faf1ccb7e28c0bb1f8852deb')

package() {
  local extension_dir="${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"

  install -d "${extension_dir}"
  bsdtar -xf "${_uuid}.shell-extension-v${pkgver}.zip" \
    -C "${extension_dir}" --no-same-owner

  install -Dm644 \
    "${extension_dir}/schemas/org.gnome.shell.extensions.vicinae.gschema.xml" \
    -t "${pkgdir}/usr/share/glib-2.0/schemas/"
  rm -r "${extension_dir}/schemas"

  install -Dm644 "${extension_dir}/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

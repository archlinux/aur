pkgname=gnome-shell-extension-screen-autorotate
pkgver=31
_pkgver=31
pkgrel=1
pkgdesc="A GNOME extension to auto-rotate screen regardless of touch mode"
arch=("any")
url="https://github.com/shyzus/gnome-shell-extension-screen-autorotate"
license=("GPL")
depends=("gnome-shell" "iio-sensor-proxy")
conflicts=("gnome-shell-extension-screen-autorotate-git")
source=("$pkgname-${_pkgver}.tar.gz::$url/archive/v${_pkgver}.tar.gz")
sha256sums=('6c54cec6c133fdfae4090ee08e54e77abe46d6d4342b897fd9afcf5ca9a440ec')

_uuid="screen-rotate@shyzus.github.io"

prepare() {
    source_dir="$srcdir/$pkgname-${_pkgver}"
    cd "$source_dir"
    local src
    for src in "${source[@]}"; do
        src="${src%%::*}"
        src="${src##*/}"

        [[ $src = *.patch ]] || continue
        echo "Applying patch $src..."
        patch -Np1 < "../$src"
    done

    # v31 declares GNOME 45–51 support upstream; no local metadata patch needed.
    grep -Fxq '    "45", "46", "47", "48", "49", "50", "51"' "$_uuid/metadata.json" || return 1
}

package() {

  source_dir="$srcdir/$pkgname-${_pkgver}/$_uuid"

  install -dm755 "${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}"
  install -Dm755 -t "${pkgdir}/usr/share/gnome-shell/extensions/${_uuid}" "${source_dir}"/*.*

  install -dm755 "${pkgdir}/usr/share/glib-2.0/schemas"
  install -Dm644 -t "${pkgdir}/usr/share/glib-2.0/schemas" "${source_dir}/schemas"/*.xml

}
# Maintainer: hellopoisonx <x1665341912@gmail.com>

_pkgname=quaver-astra
pkgname=${_pkgname}-appimage
pkgver=12.85
pkgrel=1
pkgdesc="Lightweight native-like Quaver Music client built with Go/GTK (AppImage)"
arch=('x86_64')
url="https://github.com/Team-Quaver/${_pkgname}"
license=('AGPL-3.0-only')
# The binary dlopens GTK3/X11/Wayland at runtime through purego; the bundled
# mpv (sharun) carries its own library set.
depends=(
  'gcc-libs'
  'glib2'
  'gtk3'
  'libglvnd'
  'libx11'
  'libxkbcommon'
  'mesa'
  'wayland'
)
optdepends=(
  'fuse2: FUSE mount (the AppImage falls back to extraction without it)'
  'pipewire: PipeWire audio output'
  'xdg-utils: open links in the default browser'
)
provides=('quaver-astra')
conflicts=('quaver-astra' 'quaver-astra-bin')
options=('!strip' '!debug')

_asset="Quaver-Astra-${pkgver}-linux-amd64.AppImage"
source=("${_asset}::${url}/releases/download/v${pkgver}/${_asset}")
sha256sums=('ea4d3b27507c7477ec5882a3d2f4d9b5397ff9220cde8d8067483e1984747a65')

prepare() {
  cd "$srcdir"
  rm -rf squashfs-root

  chmod +x "$_asset"

  # The AppImage runtime can extract itself without FUSE. Pull only the
  # desktop entry and hicolor icons; the AppImage itself is installed as-is.
  ./"$_asset" --appimage-extract 'red.0w0.quaver-astra.desktop' >/dev/null
  ./"$_asset" --appimage-extract 'usr/share/icons/*' >/dev/null
}

package() {
  cd "$srcdir"

  install -Dm755 "$_asset" "$pkgdir/opt/$_pkgname/$_pkgname.AppImage"

  install -d "$pkgdir/usr/bin"
  ln -s "/opt/$_pkgname/$_pkgname.AppImage" "$pkgdir/usr/bin/$_pkgname"

  # Keep the upstream desktop file name so the application's own integration
  # can overwrite the user-level copy without creating a duplicate menu entry.
  sed -e 's|^Exec=.*|Exec=quaver-astra %U|' \
      -e '/^X-AppImage-Version=/d' \
      squashfs-root/red.0w0.quaver-astra.desktop > "${pkgname}.desktop"
  install -Dm644 "${pkgname}.desktop" \
    "$pkgdir/usr/share/applications/red.0w0.quaver-astra.desktop"

  local icon
  while IFS= read -r -d '' icon; do
    install -Dm644 "$icon" "$pkgdir/usr/${icon#squashfs-root/usr/}"
  done < <(find squashfs-root/usr/share/icons -type f -name 'quaver-astra.png' -print0)
}

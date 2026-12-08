# Maintainer: loki5512344 <lolpop334gg at gmail dot com>
pkgname=anishka-bin
pkgver=1.2.0
pkgrel=2
pkgdesc='Anime search and streaming app using public sources (binary)'
arch=('x86_64')
url='https://github.com/finesoldat1k/anishka'
license=('GPL-3.0-only')
depends=('bash' 'glibc' 'gcc-libs' 'libstdc++' 'alsa-lib' 'brotli' 'bzip2' 'cairo'
         'db5.3' 'dbus' 'e2fsprogs' 'expat' 'fontconfig' 'freetype2' 'fribidi'
         'gdk-pixbuf2' 'gmp' 'graphite' 'gtk3' 'harfbuzz' 'pipewire-jack' 'keyutils'
         'libcolord' 'libcups' 'libdrm' 'libglvnd' 'libgpg-error' 'librsvg'
         'libusb' 'libx11' 'libxau' 'libxcb' 'libxdmcp' 'mesa' 'pango'
         'systemd-libs' 'wayland' 'zlib' 'gsettings-desktop-schemas'
         'hicolor-icon-theme' 'xdg-utils')
provides=("anishka=$pkgver")
conflicts=('anishka' 'anishka-git')
options=('!strip' '!debug')
source=("anishka-$pkgver-$CARCH.AppImage::$url/releases/download/v$pkgver/anishka-linux-$CARCH.AppImage")
noextract=("anishka-$pkgver-$CARCH.AppImage")
sha256sums=('dbdebb74cc8361fbb15b421bba0c6c6d807cb361b0966e7611e62bc293cecedc')

prepare() {
  chmod +x "anishka-$pkgver-$CARCH.AppImage"
  "./anishka-$pkgver-$CARCH.AppImage" --appimage-extract > /dev/null
}

package() {
  local app_id=com.finesoldatik.anishka
  install -dm755 "$pkgdir/opt/anishka" "$pkgdir/usr/bin"
  cp -a --no-preserve=ownership "$srcdir/squashfs-root/." "$pkgdir/opt/anishka/"
  # The AppImage extractor creates private directories; installed files must
  # be traversable by every user, not just the account that built the package.
  find "$pkgdir/opt/anishka" -type d -exec chmod 755 {} +
  # AppRun locates its resources using $0, so invoke it by its real path.
  printf '#!/usr/bin/bash\nexec /opt/anishka/AppRun "$@"\n' > "$pkgdir/usr/bin/anishka"
  chmod 755 "$pkgdir/usr/bin/anishka"
  install -Dm644 "$srcdir/squashfs-root/usr/share/applications/$app_id.desktop" \
    "$pkgdir/usr/share/applications/$app_id.desktop"
  install -Dm644 "$srcdir/squashfs-root/usr/share/icons/hicolor/256x256/apps/$app_id.png" \
    "$pkgdir/usr/share/icons/hicolor/256x256/apps/$app_id.png"
  install -Dm644 "$srcdir/squashfs-root/usr/share/licenses/anishka/LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

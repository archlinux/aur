# Maintainer: LogicalKarma

pkgname=flc-bin
_pkgname=flc
_appname=FLC
pkgver=9.0.8
pkgrel=2
pkgdesc="Foundry Lightweight Client: lightweight desktop app for managing and connecting to Foundry Virtual Tabletop servers"
arch=('x86_64')
url="https://github.com/phenomen/flc"
license=('MIT' 'BSD-3-Clause')
depends=('hicolor-icon-theme')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug' 'emptydirs')
source=("$_appname-$pkgver.AppImage::$url/releases/download/flc-v$pkgver/${_appname}_${pkgver}_amd64.AppImage"
        "LICENSE-$pkgver.md::https://raw.githubusercontent.com/phenomen/flc/flc-v$pkgver/LICENSE.md"
        "LICENSE-CEF.txt::https://bitbucket.org/chromiumembedded/cef/raw/master/LICENSE.txt")
noextract=("$_appname-$pkgver.AppImage")
sha256sums=('acee98d0022e9b64deb6f2f5dcaf4f6126b94f57632cd500b0d349e31590411c'
            'ce3fcf09a90630d64d885d57776b6bc5c8463e8e215f1454a3e2e25a1a92de90'
            '058c3827ffb827ff3edda471ae7e1bb1d1aa5931985f0126043ccd33409e792f')

prepare() {
  rm -rf squashfs-root
  chmod +x "$_appname-$pkgver.AppImage"
  "./$_appname-$pkgver.AppImage" --appimage-extract >/dev/null
}

package() {
  # The whole AppImage, unpacked: the app, CEF and the libraries it ships with, started through
  # its own AppRun (sharun) exactly as the AppImage does - just without mounting an image.
  local dest="$pkgdir/usr/lib/$_pkgname"
  [ -x squashfs-root/AppRun ] || { echo "ERROR: AppRun not found in the AppImage" >&2; return 1; }
  install -d "$dest"
  cp -a --no-preserve=ownership squashfs-root/. "$dest/"
  chmod -R u+rwX,go+rX,go-w "$dest"

  install -d "$pkgdir/usr/bin"
  printf '%s\n' '#!/bin/sh' "exec /usr/lib/$_pkgname/AppRun \"\$@\"" > "$pkgdir/usr/bin/$_pkgname"
  chmod 755 "$pkgdir/usr/bin/$_pkgname"

  install -Dm644 "squashfs-root/$_appname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
  sed -i -e "s|^Exec=.*|Exec=$_pkgname %U|" -e "s|^Icon=.*|Icon=$_pkgname|" -e '/^X-AppImage-/d' \
    "$pkgdir/usr/share/applications/$_pkgname.desktop"
  local png="squashfs-root/$_appname.png" w
  [ -f "$png" ] || png=squashfs-root/.DirIcon
  w=$(od -An -tu1 -j16 -N4 "$png" | awk '{print $1*16777216 + $2*65536 + $3*256 + $4}')
  case "$w" in
    16|22|24|32|48|64|96|128|256|512) install -Dm644 "$png" "$pkgdir/usr/share/icons/hicolor/${w}x${w}/apps/$_pkgname.png" ;;
    *) install -Dm644 "$png" "$pkgdir/usr/share/pixmaps/$_pkgname.png" ;;
  esac

  install -Dm644 "$srcdir/LICENSE-$pkgver.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
  install -Dm644 "$srcdir/LICENSE-CEF.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-CEF.txt"
}

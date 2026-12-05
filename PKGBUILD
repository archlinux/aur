# Maintainer: LogicalKarma

pkgname=flc-bin
_pkgname=flc
_appname=FLC
pkgver=9.0.8
pkgrel=1
pkgdesc="Foundry Lightweight Client: lightweight desktop app for managing and connecting to Foundry Virtual Tabletop servers"
arch=('x86_64')
url="https://github.com/phenomen/flc"
license=('MIT' 'BSD-3-Clause')
depends=('gtk4' 'glib2' 'gdk-pixbuf2' 'graphene' 'wayland' 'nss' 'nspr' 'at-spi2-core' 'libcups' 'dbus' 'mesa'
         'libx11' 'libxcb' 'libxcomposite' 'libxdamage' 'libxext' 'libxfixes' 'libxrandr'
         'libxkbcommon' 'cairo' 'pango' 'alsa-lib' 'expat' 'systemd-libs' 'libgcc' 'glibc' 'bash' 'hicolor-icon-theme')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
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
  cd squashfs-root
  local dest="$pkgdir/usr/lib/$_pkgname" launcher f s

  # The AppImage is packed with sharun: shared/bin holds the real programs, bin/ holds CEF
  # (libcef.so, its data files and locales) plus copies of the sharun launcher, which are skipped.
  [ -f "shared/bin/$_pkgname" ] || { echo "ERROR: shared/bin/$_pkgname not found; the AppImage layout changed" >&2; return 1; }
  [ -f bin/libcef.so ] || { echo "ERROR: bin/libcef.so not found; the AppImage layout changed" >&2; return 1; }
  s=$(stat -c %i sharun)
  install -d "$dest"
  for f in bin/*; do
    [ "$(stat -c %i "$f")" = "$s" ] && continue
    case "$f" in *.hook) continue ;; esac
    cp -a --no-preserve=ownership "$f" "$dest/"
  done
  install -Dm755 "shared/bin/$_pkgname" "$dest/$_pkgname"
  [ -f shared/bin/chrome-sandbox ] && install -Dm755 shared/bin/chrome-sandbox "$dest/chrome-sandbox"

  # Launcher: the binary loads libcef.so from its own folder.
  launcher="$pkgdir/usr/bin/$_pkgname"
  install -d "${launcher%/*}"
  printf '%s\n' '#!/bin/sh' \
    "export LD_LIBRARY_PATH=\"/usr/lib/$_pkgname\${LD_LIBRARY_PATH:+:\$LD_LIBRARY_PATH}\"" \
    "exec /usr/lib/$_pkgname/$_pkgname \"\$@\"" > "$launcher"
  chmod 755 "$launcher"

  # Desktop file and the app's own icon (the AppImage's share/icons holds unrelated icons).
  install -Dm644 "$_appname.desktop" "$pkgdir/usr/share/applications/$_pkgname.desktop"
  sed -i -e "s|^Exec=.*|Exec=$_pkgname %U|" -e "s|^Icon=.*|Icon=$_pkgname|" -e '/^X-AppImage-/d' \
    "$pkgdir/usr/share/applications/$_pkgname.desktop"
  local png="$_appname.png" w
  [ -f "$png" ] || png=.DirIcon
  w=$(od -An -tu1 -j16 -N4 "$png" | awk '{print $1*16777216 + $2*65536 + $3*256 + $4}')
  case "$w" in
    16|22|24|32|48|64|96|128|256|512) install -Dm644 "$png" "$pkgdir/usr/share/icons/hicolor/${w}x${w}/apps/$_pkgname.png" ;;
    *) install -Dm644 "$png" "$pkgdir/usr/share/pixmaps/$_pkgname.png" ;;
  esac

  install -Dm644 "$srcdir/LICENSE-$pkgver.md" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.md"
  install -Dm644 "$srcdir/LICENSE-CEF.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE-CEF.txt"
}

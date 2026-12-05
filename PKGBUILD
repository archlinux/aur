# Maintainer: n0yd <deehark87 at gmail dot com>
pkgname=windwakerhd-bin
_pkgname=wind-waker-hd
pkgver=0.5.3
pkgrel=2
pkgdesc='Native PC port of The Legend of Zelda: The Wind Waker HD (requires your own game dump)'
arch=('x86_64')
url='https://github.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp'
license=('MPL-2.0')
depends=('glibc' 'sdl3' 'vulkan-icd-loader' 'python')
optdepends=('vulkan-driver: Vulkan renderer')
provides=('windwakerhd')
conflicts=('windwakerhd')
options=('!strip' '!debug')

_dir="WindWakerHD-v${pkgver}-linux-x86_64"
source=("$url/releases/download/v$pkgver/$_dir.zip"
        "$_pkgname-$pkgver.png::https://raw.githubusercontent.com/ZeldaWWHDRecomp/ZeldaWWHDRecomp/v$pkgver/android/icon/app_icon_1024.png")
sha256sums=('fa414953c8453b8387b41465442c13478e2f19ec5149dcfeacf23247d603db59'
            'a694242c9207b074fb2ec21ab1755ca0471374f06dba6c257ad5d38fd2fd319f')

package() {
  local appdir="$pkgdir/opt/$pkgname"
  install -d "$appdir" "$pkgdir/usr/bin"
  cp -R -- "$srcdir/$_dir/." "$appdir/"
  # Without portable.txt the game keeps data in ~/.local/share/wwhd and ~/.config/wwhd
  rm -f "$appdir/portable.txt" "$appdir/Wind Waker HD.desktop"
  chmod 755 "$appdir/$_pkgname" "$appdir"/tools/bin/* "$appdir/tools/setup-in-terminal.sh"

  install -Dm644 "$srcdir/$_pkgname-$pkgver.png" "$pkgdir/usr/share/pixmaps/$_pkgname.png"
  install -Dm644 "$appdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  ln -s "/opt/$pkgname/third-party-licenses" "$pkgdir/usr/share/licenses/$pkgname/third-party"

  cat > "$pkgdir/usr/bin/$_pkgname" <<LAUNCHER
#!/bin/sh
export PYTHONDONTWRITEBYTECODE=1
cd /opt/$pkgname && exec ./$_pkgname "\$@"
LAUNCHER
  chmod 755 "$pkgdir/usr/bin/$_pkgname"

  install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$_pkgname.desktop" <<DESKTOP
[Desktop Entry]
Type=Application
Name=Wind Waker HD
Comment=The Wind Waker HD (native PC port); the first start prepares the game from your own disc dump
Exec=$_pkgname
Icon=$_pkgname
Terminal=false
Categories=Game;AdventureGame;
Actions=setup;

[Desktop Action setup]
Name=Setup (repair, update, change the game)
Exec=$_pkgname --setup
DESKTOP
}

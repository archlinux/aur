# Maintainer: Umar Alfarouk <medrivia@gmail.com>

_pkgname=friction
pkgname=friction-bin
pkgver=1.0.0
pkgrel=1
pkgdesc="Motion graphics and animation app"
arch=('x86_64')
url="https://friction.graphics/"
license=('GPL-3.0-or-later')
depends=('fontconfig' 'freetype2' 'glib2' 'hicolor-icon-theme' 'libgcc' 'libglvnd'
         'libice' 'libpulse' 'libsm' 'libstdc++' 'libx11' 'libxau' 'libxext' 'wayland')
provides=("friction=$pkgver")
conflicts=('friction')
options=('!debug')
source=("$_pkgname-$pkgver-linux-x86_64.tar.xz::https://github.com/friction2d/$_pkgname/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.xz")
sha256sums=('2aacb1e60ff7821312de98dbf26c0886111aab1e0324f3b135d238864b30af94')

package() {
  cd "$srcdir/$_pkgname-$pkgver-linux-x86_64"

  # Self-contained bundle: patched Qt5, ffmpeg 4.4, Skia and plugins live in
  # lib/ (RPATH $ORIGIN/../lib) and plugins/ (qt.conf Prefix = ..), so keep the
  # upstream layout intact under /usr/lib and expose the binary via a symlink.
  install -d "$pkgdir/usr/lib/$_pkgname"
  cp -a bin lib plugins "$pkgdir/usr/lib/$_pkgname/"

  install -d "$pkgdir/usr/bin"
  ln -s "/usr/lib/$_pkgname/bin/friction" "$pkgdir/usr/bin/friction"

  install -Dm644 share/applications/graphics.friction.Friction.desktop \
    "$pkgdir/usr/share/applications/graphics.friction.Friction.desktop"
  install -Dm644 share/metainfo/graphics.friction.Friction.appdata.xml \
    "$pkgdir/usr/share/metainfo/graphics.friction.Friction.appdata.xml"
  install -Dm644 share/mime/packages/graphics.friction.Friction.xml \
    "$pkgdir/usr/share/mime/packages/graphics.friction.Friction.xml"
  install -d "$pkgdir/usr/share/icons"
  cp -a share/icons/hicolor "$pkgdir/usr/share/icons/"

  install -Dm644 share/doc/$_pkgname-$pkgver/LICENSE.md \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

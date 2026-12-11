# Maintainer: le0nxx <le0nxx@users.noreply.github.com>
pkgname=larpcity-bin
_pkgbase=larpcity
pkgver=1.3.1rc4
pkgrel=2
pkgdesc='Xbox Series compatibility layer that runs the title through Wine/Proton (LarpCity, Linux/Proton build)'
arch=('x86_64')
url='https://larpcity.xyz'
license=('GPL-3.0-or-later')
depends=('bash' 'hicolor-icon-theme' 'umu-launcher' 'winetricks' 'cabextract')
optdepends=('mangohud: FPS/CPU/GPU overlay, enabled with MANGOHUD=1')
provides=("$_pkgbase")
conflicts=("$_pkgbase" "$_pkgbase-git")
options=(!strip !debug)

_tag='v1.3.1-linux-rc.4'
_zip="larp-${_tag}-linux-FULL.zip"

source=(
  "$_zip::https://github.com/larpcity/larp/releases/download/$_tag/$_zip"
  'larpcity.sh'
  'larpcity-config.py'
  'larpcity.desktop'
  'larpcity-config.desktop'
  'larpcity.svg'
  'larpcity-256.png'
)
sha256sums=(
  '563c92d63fa9481085730c0edcd50ebd93394a82161132ee13f04791655cb1ef'
  'SKIP'
  'SKIP'
  'SKIP'
  'SKIP'
  'SKIP'
  'SKIP'
)

package() {
  install -dm755 "$pkgdir/opt/$_pkgbase"
  bsdtar -xf "$srcdir/$_zip" -C "$pkgdir/opt/$_pkgbase" --strip-components=1

  chmod 755 "$pkgdir/opt/$_pkgbase/linux/"*.sh
  chmod 644 "$pkgdir/opt/$_pkgbase/linux/config.example.env"

  install -Dm755 "$srcdir/larpcity.sh" "$pkgdir/usr/bin/$_pkgbase"
  install -Dm755 "$srcdir/larpcity-config.py" "$pkgdir/usr/bin/$_pkgbase-config"
  install -Dm644 "$srcdir/larpcity.desktop" "$pkgdir/usr/share/applications/$_pkgbase.desktop"
  install -Dm644 "$srcdir/larpcity-config.desktop" "$pkgdir/usr/share/applications/$_pkgbase-config.desktop"
  install -Dm644 "$srcdir/larpcity.svg" "$pkgdir/usr/share/icons/hicolor/scalable/apps/$_pkgbase.svg"
  install -Dm644 "$srcdir/larpcity-256.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_pkgbase.png"

  install -Dm644 "$pkgdir/opt/$_pkgbase/LICENSE.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

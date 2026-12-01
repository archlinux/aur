# Maintainer: Rodney van den Velden <rodney@dfagaming.nl>

_pkgname=gomuks-desktop
pkgname=${_pkgname}-bin
pkgver=26.11.1
pkgrel=1
pkgdesc="Desktop client for a Matrix client written in Go."
arch=(x86_64)
url="https://github.com/gomuks/gomuks"
license=('AGPL-3.0-only')
provides=("gomuks-desktop")
conflicts=("gomuks-desktop")
options=(!debug)
source=(
  "gomuks-desktop.sh"
  "gomuks-desktop.desktop"
  "https://update.gomuks.app/desktop-stable/linux/x64/${_pkgname}-linux-x64-$pkgver.zip"
  "${url}/raw/refs/tags/v0.2611.1/desktop/icon.png"
)
sha256sums=('53788d18c3c0d384e15cb49afdeb1c236a7bc88c367032d7b4b80e2687bf5742'
            '74496aa03a006a5e7e83089f2a01964408ac43eb545d312392c2a800adcfc86b'
            '394d837ebffdcda5aa2eb608fc5f2504ed6d8ba67c837d22337513385360bf56'
            '83927c4e09b56ff5415ece47e5227ebd6d0e6167d951a588d0c1aaec12ff8490')

package() {
  mkdir -p "$pkgdir/opt/${_pkgname}"
  cp -r "$srcdir/gomuks-desktop-linux-x64/"* "$pkgdir/opt/${_pkgname}/"
  mkdir -p "$pkgdir/usr/bin"
  install -Dm755 "$srcdir/${_pkgname}.sh" "$pkgdir/usr/bin/${_pkgname}"
  install -Dm755 "$srcdir/${_pkgname}.desktop" "$pkgdir/usr/share/applications/${_pkgname}.desktop"
  install -Dm644 "$srcdir/icon.png" "$pkgdir/usr/share/pixmaps/${_pkgname}.png"
}

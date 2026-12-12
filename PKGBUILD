# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Stefan Husmann <stefan-husmann@t-online.de>
# Contributor: Gen2ly         <toddrpartridge@gmail.com>
# Contributor: Anton Bazhenov <anton.bazhenov at gmail>
# Contributor: Nathan Owe     <ndowens04 at gmail>

_pkgname=Arachnophilia
pkgname=arachnophilia
pkgver=5.5.2953
pkgrel=1
pkgdesc="A web page development workshop and general programming tool"
arch=('any')
url="https://www.arachnoid.com/$pkgname/index.php"
license=('GPL-3.0-or-later' 'LicenseRef-CareWare')
depends=('java-environment' 'bash' 'desktop-file-utils')
makedepends=('curl')

source=("$_pkgname-$pkgver.jar::https://www.arachnoid.com/$pkgname/$_pkgname.jar"
        "https://www.arachnoid.com/lutusp/old_articles/careware.rtf"
        "https://www.arachnoid.com/$pkgname/index.php"
        "${pkgname}.desktop"
        "${pkgname}.sh")
sha256sums=('131763f167ab011692b0a2bc4772b635de4b3c72d231f6a6533dc36fec662b49'
            'b170b0beb4fee26fb9f60529cf87d418396571459b95210b19437596407d3426'
            '25fd70fe28dbf6e65132bca9dc68259aa63a4a5b3abf4134fa59dc44fb9c06ce'
            'e1ae7e1cdfcf66011fae5f4e2e1c46b4f00fb2ea58edf74ba146896f04d70c98'
            '6b772081e74eb9551102f6331bc3f4114d1dcfdea7798b9cc1a5ff8c2d73a422')

# pkglint: ignore=PB106
DLAGENTS=('http::/usr/bin/curl -A "Mozilla/4.0" -kfLC - --retry 3 --retry-delay 3 -o %o %u')

noextract=("$_pkgname-$pkgver.jar")

package() {
  cd "${srcdir}"

  # Install program files
  install -Dm755 ${pkgname}.sh "$pkgdir"/usr/bin/${pkgname}
  install -Dm644 $_pkgname-$pkgver.jar "$pkgdir"/usr/share/${pkgname}/$_pkgname.jar

  # Install a desktop entry
  bsdtar -xf $_pkgname-$pkgver.jar $_pkgname.png
  install -Dm644 $_pkgname.png  "$pkgdir"/usr/share/pixmaps/${pkgname}.png
  install -Dm644 ${pkgname}.desktop \
   "$pkgdir"/usr/share/applications/${pkgname}.desktop

  # Install a license file
  install -Dm644 careware.rtf \
   "$pkgdir"/usr/share/licenses/${pkgname}/careware.rtf
}


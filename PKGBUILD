# This PKGBUILD is part of the VDR4Arch project [https://github.com/vdr4arch]

# Maintainer: Christopher Reimer <mail+vdr4arch[at]c-reimer[dot]de>
pkgname=ttf-vdrsymbols
pkgver=20100612
pkgrel=2
pkgdesc="TrueType font that includes the symbols used by some VDR plugins and patches"
arch=('any')
license=('custom')
url="https://web.archive.org/web/http://andreas.vdr-developer.org/fonts/index.html"
conflicts=('vdrsymbols-ttf')
replaces=('vdrsymbols-ttf')
source=("https://web.archive.org/web/http://andreas.vdr-developer.org/fonts/download/vdrsymbols-ttf-20100612.tgz"
        "https://raw.githubusercontent.com/dejavu-fonts/dejavu-fonts/master/LICENSE")
sha256sums=('63107e25c0e4b5ae5aadef8e4323ff58a0cbd2f965827d26dba6d4f664370bf4'
            '7a083b136e64d064794c3419751e5c7dd10d2f64c108fe5ba161eae5e5958a93')

package() {
  mkdir -p "$pkgdir/usr/share/fonts/TTF"
  install -m644 $srcdir/*/*.ttf $pkgdir/usr/share/fonts/TTF/

  install -Dm644 $srcdir/LICENSE $pkgdir/usr/share/licenses/$pkgname/LICENSE
}

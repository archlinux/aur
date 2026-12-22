# Maintainer: Sol Bekic <s+aur at s-ol dot nu>
# Maintainer: keelah <arch at keelah dot cc>
pkgname=kodelife
pkgver=1.3.1.220
pkgrel=1
pkgdesc='Real-time GPU shader editor, live-code performance tool and graphics prototyping sketchpad'
url='https://hexler.net/software/kodelife'
license=('unknown')
arch=('x86_64')
depends=('alsa-lib' 'libcurl-gnutls' 'gst-plugins-base-libs')
source=("https://hexler.net/pub/kodelife/$pkgname-$pkgver-linux-x64.zip"
        "$pkgname.png::https://hexler.net/site/images/app_icons/png_black/KodeLife-icon.png"
        "$pkgname.desktop")
sha256sums=('79bbed755c41631e6de7b2828080266ce156b5aa5df9a0a3a253be3a708cbe76'
            'b6102d822e31e5cedf9b7bc080c127b72610ca805eca80d1b32826fd1b3cb876'
            'd8395806fc0078ffad0bb29f1edb38c7aa9122c3b5b8d2d4e1349127bfb09566')

package() {
	install -D -m755 "$srcdir/KodeLife" "$pkgdir/usr/bin/KodeLife"
	install -D -m644 "$srcdir/$pkgname.png" "$pkgdir/usr/share/pixmaps/$pkgname.png"
	install -D -m644 "$srcdir/$pkgname.desktop" "$pkgdir/usr/share/applications/$pkgname.desktop"
}

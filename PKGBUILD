# Maintainer: alex3236 <me@alex3236.moe>

pkgname=ttf-gwm-sans
pkgver=1.00
pkgrel=1
pkgdesc="GWM Sans (长城共享体) UI fonts: Chinese-Latin, W1G-Latin, Arabic, Hebrew and Thai"
arch=('any')
url="https://www.gwm.com.cn/gwmsans/fontdownload.html"
license=('LicenseRef-GWMSans')
provides=('gwmsans-fonts')
conflicts=('gwmsans-fonts')
source=(
  "GWMSansAll-${pkgver}.zip::https://res.gwm.com.cn/GwmCn/fonts/gwmsans/package/GWMSansAll.zip"
  "gwmsans-license.txt"
)
sha256sums=('f435b53cd0b1962a801e4e31391ee34af69bb5907ffd85a6967297eefb7c8308'
            '13e6a59f32a8e38d2a9ec4086067c33a06c3bef846864b3ba11f781a12db2bd3')

package() {
  # only the desktop TrueType set: the OpenType files are CFF duplicates of the
  # same families (identical name tables), and the WOFF/WOFF2 sets are web-only
  bsdtar -xf "$srcdir/GWMSansAll-${pkgver}.zip" -C "$srcdir" \
    '*/Desktop_Fonts/TrueType/*.ttf'
  install -d "$pkgdir/usr/share/fonts/gwmsans"
  find "$srcdir" -path '*/Desktop_Fonts/TrueType/*.ttf' \
    -exec install -m644 {} "$pkgdir/usr/share/fonts/gwmsans/" \;
  install -Dm644 "$srcdir/gwmsans-license.txt" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

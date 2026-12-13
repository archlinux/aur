# Contributor: Luis Martinez <luis dot martinez at tuta dot io>
# Contributor:  Dimitris Kiziridis <ragouel at outlook dot com>
# Maintainer: tee < teeaur at duck dot com >

pkgname=lines
pkgver=5.5
pkgrel=1
pkgdesc='A modern and minimalist IDE supporting over 150 programming languages'
arch=('x86_64')
url="https://www.creatixbih.com/lines"
license=('LicenseRef-freeware')
provides=('lines-code-editor')
depends=('gtk3' 'hicolor-icon-theme' 'libxss' 'nss')
makedepends=('gendesk')
source=("${pkgname}-${pkgver}.zip::https://www.creatixbih.com/dl/files/lines_linux_x64.zip")
b2sums=('32b62e5744cf314507b8d33caec6888eb1cf0822f288754eafd52ee3ae3fc35325d1423412644c85113125902746edecc8393e3424ac41e0dc5186b15851dca0')

package() {
  install -d "$pkgdir/opt/$pkgname/" "$pkgdir/usr/bin/"
  cp -a --no-preserve=ownership Lines/* "$pkgdir/opt/$pkgname/"
  ln -s /opt/lines/lines "$pkgdir/usr/bin/lines"
  install -Dm644 "$pkgdir/opt/$pkgname/app/license.txt" -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 "$pkgdir/opt/lines/app/res/lines_16.png" -t "$pkgdir/usr/share/icons/hicolor/16x16/apps/"
  install -Dm644 "$pkgdir/opt/lines/app/res/lines.png" -t "$pkgdir/usr/share/icons/hicolor/256x256/apps/"
  gendesk -f -n --pkgname "$pkgname" \
          --pkgdesc "$pkgdesc" \
          --name "Lines" \
          --genericname "Text Editor" \
          --comment "$pkgname" \
          --exec "$pkgname" \
          --categories "Utility;Development;IDE"
  install -Dm644 "$pkgname.desktop" -t "$pkgdir/usr/share/applications/"
}

# vim:set ts=2 sw=2 et:

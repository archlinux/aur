# Maintainer: Ahmed W. <oneofone@gmail.com>
# old maintainer:   M.Reynolds <blackboxnetworkproject@gmail.com>
# shellcheck disable=SC2034,SC2154

pkgname=tastytrade
pkgver=2.20261208
pkgrel=1
pkgdesc="One of the fastest, most reliable, and most secure trading platforms in the world."
arch=('x86_64')
url='https://tastytrade.com/'
license=('custom:commercial')
depends=('gtk3' 'libnotify' 'nss' 'libxss' 'libxtst' 'xdg-utils' 'at-spi2-core' 'util-linux-libs' 'libsecret' 'alsa-lib' 'mesa' 'tar')
optdepends=('libappindicator-gtk3: tray icon'
	'libnotify: desktop notifications'
	'libsecret: store credentials in the system keyring'
	'xdg-utils: open links in the default browser')
conflicts=('tastytrade-bin')
options=('!strip')
source=("${pkgname}-${pkgver}.tar.xz::https://download.tastytrade.com/desktop-2.0/tastytrade-linux-x64-latest.pacman")
sha512sums=('6412ff8a8bdab45dbacaeeabd5fd4e6c2f317346ebdd3cd9cbe5b3392b2787b6d8bae429b287fbb202bd5bd34836f126b3d4be2c390d450e5e5b59d4789b39ec')

prepare() {
	DF="usr/share/applications/tastytrade.desktop"
	sed -i 's|^Name=tastytrade 2.0|Name=TastyTrade|' "$DF"
	sed -i 's|^Exec="/opt/tastytrade 2.0/tastytrade"|Exec=/usr/bin/tastytrade|' "$DF"
	rm .PKGINFO .INSTALL .MTREE
}

package() {
	install -d "${pkgdir}/usr/lib/${pkgname}"
	cp -a "${srcdir}/opt/tastytrade 2.0/." "${pkgdir}/usr/lib/${pkgname}/"

	install -d "${pkgdir}/usr/bin"
	ln -s "/usr/lib/${pkgname}/tastytrade" "${pkgdir}/usr/bin/${pkgname}"

	install -Dm 644 "${srcdir}/usr/share/applications/tastytrade.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
	install -Dm 644 "${srcdir}/usr/share/icons/hicolor/512x512/apps/tastytrade.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"

	install -d "${pkgdir}/usr/share/licenses/${pkgname}"
	ln -s "/usr/lib/${pkgname}/LICENSE.electron.txt" "${pkgdir}/usr/share/licenses/${pkgname}/"
	ln -s "/usr/lib/${pkgname}/LICENSES.chromium.html" "${pkgdir}/usr/share/licenses/${pkgname}/"
}

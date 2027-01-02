# Maintainer: Quinn Heath <qheath@bu.edu>
# Most recent update Jan. 1, 2027.
#
# USE AT YOUR OWN RISK. NO GUARANTEES OR WARRANTIES PROVIDED BY PKGBUILD AUTHOR
# OR ANY FUTURE PACKAGE MAINTAINER. PKGBUILD AUTHOR UNAFFILIATED WITH UPSTREAM.
# 
# WARNING: This package can be granted access to your real life financial trading and brokerage accounts. Do so at your own risk.

pkgname=degenview-bin
pkgver=v.6.0.rc.64
pkgrel=1
pkgdesc="TradingView alternative with Pine Script & MT5 Support (release candidate binary, x86_64)"
# ARM binaries and Flatpak available on project website, not supported in this initial PKGBUILD.
arch=('x86_64')
url="https://degenview.app/download/"
license=('AGPL-3.0-or-later' 'OFL-1.1-no-RFN')
groups=()
depends=('gtk3')
makedepends=()
checkdepends=()
optdepends=()
provides=('degenview={$pkgver}')
conflicts=('degenview')
replaces=()
backup=()
options=('!lto' '!strip')
install=
source=("https://github.com/degenview/degenview/releases/download/v0.6.0-rc.64/DegenView-v0.6.0-rc.64-linux-x64.tar.gz")
noextract=()
sha256sums=()
sha256sums=('a90698ad19df549fc09c4de164c380b064174b7f0f7606ad7ac831b9104e10b8')
validpgpkeys=()

package() {
	install -Dm0644 "${srcdir}/degenview.png" "${pkgdir}/usr/share/icons/hicolor/512x512/apps/degenview.png"
	install -Dm0644 "${srcdir}/degenview.desktop" "${pkgdir}/usr/share/applications/degenview.desktop"
	install -Dm0755 degenview -t "${pkgdir}/usr/bin"
}

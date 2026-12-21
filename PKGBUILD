# Maintainer: Loek Le Blansch <loek dot le-blansch dot pv at renesas dot com>
pkgname=skmt-bin
pkgver=1.13
pkgrel=1
epoch=1
pkgdesc="Support tool for key management systems and secure functions using Renesas security IP"
arch=(x86_64)
url="https://www.renesas.com/en/software-tool/security-key-management-tool"
license=('custom')
depends=()
makedepends=()
optdepends=()
provides=(skmt)
conflicts=(skmt)
options=(!strip !debug)
_installer="SecurityKeyManagementTool_v${pkgver/./}${alpha:+_alpha}${alpha}_Linux.tar.gz"
source=(
	"file:///$_installer"
	"skmt.desktop"
)
sha256sums=(
	'22c0bdeaf07f6319a6de7bd4529cac4fbab318aff52bba09764aff12e3fe0671'
	'ed3cdafe9a2e919f8b8fb847e981ab9f20f61533c786c3936cba547ae302200a'
)

package() {
	mkdir -p "$pkgdir/opt/renesas" "$pkgdir/usr/bin"
	cp -r "$srcdir/${_installer%%.*}" "$pkgdir/opt/renesas/skmt"
	ln -sf "/opt/renesas/skmt/cli/skmt" "$pkgdir/usr/bin/skmt"
	install -Dm644 "$srcdir/skmt.desktop" "$pkgdir/usr/share/applications/skmt.desktop"
	install -dm777 "$pkgdir/opt/renesas/skmt/workspace"
}


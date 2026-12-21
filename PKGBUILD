# Maintainer: aurrrrrr <no email>

_pkgname=gomuks-web
pkgname=${_pkgname}-bin
pkgver=0.2612.0
pkgrel=1
pkgdesc="A Matrix client written in Go using mautrix-go. Web Frontend."
arch=(x86_64 aarch64 armv7h)
url="https://github.com/gomuks/gomuks"
license=('AGPL-3.0-only')
groups=()
depends=()
makedepends=() 
provides=("gomuks-web")
conflicts=("gomuks-web")
replaces=()
backup=()
options=(!debug)
source=("${url}/archive/refs/tags/v${pkgver}.tar.gz")

_bin_base_source="${url}/releases/download/v${pkgver}/gomuks"
source_x86_64=("gomuks-${pkgver}.bin-x86_64::$_bin_base_source-amd64")
source_aarch64=("gomuks-${pkgver}.bin-aarch64::$_bin_base_source-arm64")
source_armv7h=("gomuks-${pkgver}.bin-armv7h::$_bin_base_source-arm")

sha256sums=('f2c9f8eea68e7a0024f82a816ee21c482c6192372e0981eac7578f79d49b4988')
sha256sums_x86_64=('7a34814a0a1a9f10948e7ba060540874b0c004fd3af10a4cdfb641ae4bc603a8')
sha256sums_aarch64=('06147610220f87d778b4ed856741fa5cadaba16becda0ac6bcc5f7fb71e7b5c9')
sha256sums_armv7h=('76f8763d81a24677a512c3b868702a2dddbd7e568591294b346a860c2fd3a14c')


package() {
	cd "$srcdir"

	install -Dm755 "gomuks-${pkgver}.bin-$CARCH" "$pkgdir/usr/bin/${_pkgname}"

	cd "$srcdir/gomuks-$pkgver"
	install -Dm644 -t "$pkgdir/usr/share/licenses/${_pkgname}" LICENSE
	install -Dm644 -t "$pkgdir/usr/share/doc/${_pkgname}" README.md CHANGELOG.md
	
}


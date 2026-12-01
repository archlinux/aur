# Maintainer: Niklas Schönberg <niklas@foonly.dev>

pkgname=foondot
pkgver=1.0.3
pkgrel=1
pkgdesc="A simple dotfile sync utility written in Go."
url="https://github.com/foonly/${pkgname}"
license=("GPL-2.0-or-later")
arch=("x86_64")
provides=("foondot")
conflicts=("foondot")
makedepends=("go")
optdepends=("git: for the sync command")
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
options=(!debug !lto)
sha256sums=('77bacf82bb40867f54ebecde8d4a17bf6f512295df6a5a9589b051174c703a9a')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	CGO_ENABLED=0 go build -v -trimpath -ldflags="-X main.version=v${pkgver}"
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	install -Dm755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}

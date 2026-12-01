# Maintainer: Niklas Schönberg <niklas@foonly.dev>

pkgname=foondot
pkgver=1.0.4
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
sha256sums=('d74c4711ee05c86c5879a387db077a4fce856497cb7827a0d81868e6c177a29b')

build() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	CGO_ENABLED=0 go build -v -trimpath -ldflags="-X main.version=v${pkgver}"
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}"

	install -Dm755 "${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}

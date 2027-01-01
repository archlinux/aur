# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=pvolok
_upstream=dekit
pkgname=mprocs
pkgver=0.12.1
pkgrel=1
pkgdesc="Run multiple commands in parallel (now dekit; installs both dekit and mprocs)"
arch=('x86_64' 'aarch64')
url="https://github.com/${_pkgauthor}/${_upstream}"
license=('MIT')

provides=("${pkgname}" "${_upstream}")
conflicts=("${_upstream}" "${_upstream}-bin")
makedepends=('rust')
# GCC LTO objects of the bundled QuickJS do not link into the Rust proc macro
options=('!lto')

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/${_pkgauthor}/${_upstream}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('b2ee76d7d0f1deedec7be9b08381def818996617398813f8fa3be8cfc7983190')

build() {
	cd ${_upstream}-${pkgver} || exit 1

	RUSTFLAGS="--remap-path-prefix=$(pwd)=/build/" cargo build --release --locked
}

package() {
	cd ${srcdir}/${_upstream}-${pkgver} || exit 1

	install -Dm755 "target/release/${_upstream}" "${pkgdir}/usr/bin/${_upstream}"
	# started as `mprocs`, dekit runs the legacy mprocs CLI
	ln -s ${_upstream} "${pkgdir}/usr/bin/${pkgname}"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "CHANGELOG.md" "${pkgdir}/usr/share/doc/${pkgname}/CHANGELOG.md"
}

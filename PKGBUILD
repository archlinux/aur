# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_pkgauthor=lolt3under
_pkgname=se-rs
_appname=${_pkgname%-rs}
pkgname=${_pkgname}
pkgdesc="A structural text editor for searching and rewriting byte ranges"

pkgver=1.0.0
pkgrel=1
_pkgvername=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('x86_64' 'aarch64')

url="https://github.com/${_pkgauthor}/${_pkgname}"

license=('BSD-3-Clause')

makedepends=('rust' 'pkgconf')
depends=('glibc' 'libgcc')

provides=("${_appname[@]}")
conflicts=("${_appname}")

source=("${pkgname}-${pkgver}.crate::${url}/releases/download/${_pkgvername}/${pkgname}-${pkgver}.crate")
sha256sums=('d500d324e621e9240ba2239214f40e922f2cc1a99a7f382368f6d57fbf63ecfb')


prepare() {
	cd "${srcdir}/${pkgname}-${pkgver}/docs/" || exit 1

	mv "README.md" "WIKI.md"
	for doc in *.md; do
		ext="${doc##*.}"
		base="${doc%.*}"
		mv -f "${doc}" "${doc}.tmp"
		mv -f "${doc}.tmp" "${base^^}.${ext}"
	done
}

build() {
	cd "${srcdir}/${pkgname}-${pkgver}/" || exit 1

	RUSTFLAGS="--remap-path-prefix=$(pwd)=/build/" cargo build --release --locked
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}/" || exit 1

	install -Dm755 "target/release/${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "man/${_appname}.1" "${pkgdir}/usr/share/man/man1/${_appname}.1"

	for doc in docs/*.md; do
		install -Dm644 "${doc}" "${pkgdir}/usr/share/doc/${pkgname}/$(basename ${doc})"
	done

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

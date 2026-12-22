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


build() {
	cd "${srcdir}/${pkgname}-${pkgver}/" || exit 1

	RUSTFLAGS="--remap-path-prefix=$(pwd)=/build/" cargo build --release --locked

	cd "docs/" || exit 1

	mv "README.md" "WIKI.md"
	for doc in *.md; do
		ext="${doc##*.}"
		base="${doc%.*}"
		mv -f "${doc}" "${doc}.tmp"
		mv -f "${doc}.tmp" "${base^^}.${ext}"
	done
}

package() {
	cd "${srcdir}/${pkgname}-${pkgver}/" || exit 1

	install -Dm755 target/release/${_appname} -t "${pkgdir}/usr/bin/"

	install -Dm644 man/${_appname}.1 -t "${pkgdir}/usr/share/man/man1/"

	install -Dm644 README.md -t "${pkgdir}/usr/share/doc/${pkgname}/"

	install -Dm644 docs/*.md -t "${pkgdir}/usr/share/doc/${pkgname}/docs/"

	install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

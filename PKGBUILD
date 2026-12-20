# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

pkgauthor=haris-rancevas
pkgname=tie
pkgdesc="A fast, mouse-friendly code editor for your terminal"

pkgver=1.3.5
pkgrel=1
pkgvername=v${pkgver}

arch=('x86_64' 'aarch64')
_barch=('linux-amd64' 'linux-arm64')

url="https://github.com/${pkgauthor}/${pkgname}"
_urlraw="https://raw.githubusercontent.com/${pkgauthor}/${pkgname}/${pkgvername}"

license=('GPL-3.0')

makedepends=('go')

provides=("${pkgname}")

source=("${pkgname}-${pkgver}.tgz::${url}/archive/${pkgvername}.tar.gz")
sha256sums=('1d159693a42de002a1a0be636f6e5ea7546bbad2cbaf863a631cfb3c27bf346e')


prepare() {
	cd "${srcdir}/${pkgname}-${pkgver}/" || exit 1

	go mod tidy
}

build() {
	cd "${srcdir}/${pkgname}-${pkgver}/" || exit 1

	go build -trimpath -ldflags "-X main.version=${pkgver}" -o "build/${pkgname}" ./cmd/${pkgname}
}

# check() {
# 	cd "${srcdir}/${pkgname}-${pkgver}/" || exit 1
#
# 	go test -v -skip '^TestDeletingAnOpenFileLeavesItUnsavedUntilSaveRecreatesIt$' ./...
# }

package() {
	cd "${srcdir}/${pkgname}-${pkgver}/" || exit 1

	install -Dm755 "build/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "docs/configuration.md" "${pkgdir}/usr/share/doc/${pkgname}/CONFIGURATION.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

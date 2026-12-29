# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: FixFromDarkness <aur@forestfox.tk>
# Contributor: Asuka Minato

_pkgauthor=szabodanika
_pkgname=microbin
pkgname=${_pkgname}-bin
pkgver=2.2.0
_pkgvername=v${pkgver}
pkgrel=1
pkgdesc="A secure, configurable file-sharing and URL shortening web app written in Rust."

arch=('x86_64' 'i686' 'arm' 'armv7h' 'aarch64')
_barch=('x86_64-unknown-linux-musl' 'i686-unknown-linux-musl' 'arm-unknown-linux-musleabihf' 'armv7-unknown-linux-musleabihf' 'aarch64-unknown-linux-musl')

url="https://github.com/${_pkgauthor}/${_pkgname}"
_urlraw="https://raw.githubusercontent.com/${_pkgauthor}/${_pkgname}/${_pkgvername}"

license=('BSD-3-Clause')

provides=("${_pkgname}")
conflicts=("${pkgname%-bin}")

backup=("etc/${_pkgname}/${_pkgname}.env")

install="${pkgname}.install"

source=("${_pkgname}.env"
		"${_pkgname}.service"
		"${_pkgname}.sysusers"
		"${_pkgname}.tmpfiles"
		"${pkgname}.install"
		"LICENSE-${pkgver}::${_urlraw}/LICENSE"
		"README-${pkgver}.md::${_urlraw}/README.md")
source_x86_64=("${_pkgname}-${arch[0]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_pkgvername}-${_barch[0]}.tar.gz")
source_i686=("${_pkgname}-${arch[1]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_pkgvername}-${_barch[1]}.tar.gz")
source_arm=("${_pkgname}-${arch[2]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_pkgvername}-${_barch[2]}.tar.gz")
source_armv7h=("${_pkgname}-${arch[3]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_pkgvername}-${_barch[3]}.tar.gz")
source_aarch64=("${_pkgname}-${arch[4]}-${pkgver}.tgz::${url}/releases/download/${_pkgvername}/${_pkgname}-${_pkgvername}-${_barch[4]}.tar.gz")
sha256sums=('583df49c44bceb7f93f712caf3eaa33170e49d2a345f85c5a6e11256772e1af9'
            'fdbdae9934701a0b64564f74135d5887970477e61e1c50aa7dfa66e2ec47e407'
            '40ae0f45c7c779dc8e8e68955144a56bb71f710564eb1500193912ed53e844e1'
            '625d8ee0470bc79ad1b03c870161cb26506a4a407c971a296abc7ad6dbf81783'
            '15a4e601622a4e80fcf5f564f526f98e43f3fe69335d3c84e7d06fcbb5378fce'
            'f63461879d64e4adbd0d815a63080c8fd9cfcbf2eb935346b91c769736d9b7aa'
            '84f3aabfac2b46f8c16929fc85c1929d43b394689decb9279d3d377484385038')
sha256sums_x86_64=('ac605b805f6d35467200d0448171f2a7bfb68718b29b145470e5bb5121ac9679')
sha256sums_i686=('8570fae37f1d2efc1d4d367a23dbb6d6e74b04ade4b3c6dab59c2ab581439c67')
sha256sums_arm=('b14674cefd9b5ebe6549866f55c6bd67e77d7d7a3b5dcdc4705fcf6cc961ea5f')
sha256sums_armv7h=('afcf320c909a7c5a7366cc5eb3b66bbdbaaeecde667e9ae2b0e9dd99e41d00ec')
sha256sums_aarch64=('1ed590752acaa6f6e10e78e7df8142aadb3787f707a73c22433770ab3cdb8f39')

package() {
	install -Dm0755 "${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"

	install -Dm644 "${_pkgname}.env" "${pkgdir}/etc/${_pkgname}/${_pkgname}.env"

	install -Dm644 "${_pkgname}.service" "${pkgdir}/usr/lib/systemd/system/${_pkgname}.service"

	install -Dm644 "${_pkgname}.sysusers" "${pkgdir}/usr/lib/sysusers.d/${_pkgname}.conf"
	install -Dm644 "${_pkgname}.tmpfiles" "${pkgdir}/usr/lib/tmpfiles.d/${_pkgname}.conf"

	install -Dm644 "README-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
	install -Dm644 "LICENSE-${pkgver}" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

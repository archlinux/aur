# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: rezky_nightky <oxyzenQ@proton.me>

_gitauthor=oxyzenQ-systems
_gitname=cosmostrix
_appname=${_gitname}
pkgname=${_gitname}-bin
pkgdesc="Professional-grade cinematic Matrix rain renderer for serious terminal environments"

pkgver=100.5.0
pkgrel=1
_gitversion=v${pkgver}

_cpu=v3
_libc=musl

arch=('x86_64')
_barch=("linux-amd64-${_cpu}-${_libc}")

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('AGPL-3.0-only' 'LicenseRef-Commercial')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('curl')

options=('!strip')

_asset="${_gitname}-${_gitversion}-${_barch[0]}.tar.gz"

source_x86_64=("${_ghurl}/releases/download/${_gitversion}/${_asset}"{,.b3sum,.sha512sum,.shake256})
sha256sums_x86_64=('db476654bef15831d65bbb6f2254a5a455fa24b12054b24ee8a1db165e9c8606'
                   'eb097cc94128c3d60fd069cc3adcf96bdb149e8a18ec3afca441b6743667fb0a'
                   'c16d90aa372689540a2a7d4520dd6cf78d2131055be520908cdb7dc7f9aeb8e2'
                   'a2f21ad53a14b6ccc69ef3447c3e0a72ef7234fe3c9aad38699481114eb93c03')


verify() {
	msg2 "Verifying SHA512 checksum (required)..."
	(
		sha512sum --check "${_asset}.sha512sum"
	)

	msg2 "Verifying BLAKE3 checksum (optional)..."
	(
		b3sum --check "${_asset}.b3sum"
	)

	msg2 "Verifying SHAKE256 checksum (optional, quantum-resistant)..."
	(
		COMPUTED=$(python3 -c "
			import hashlib
			data = open('${_asset}', 'rb').read()
			print(hashlib.shake_256(data).hexdigest(64))
			")
		EXPECTED=$(awk '{print $1}' "${_asset}.shake256")
		[ "${COMPUTED}" = "${EXPECTED}" ] || {
			error "SHAKE256 verification FAILED"
			return 1
		}
	)
}

package() {
	cd "${srcdir}" || return 1

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: rezky_nightky <oxyzenQ@proton.me>

_gitauthor=oxyzenQ-systems
_gitname=cosmostrix
_appname=${_gitname}
pkgname=${_gitname}-bin
pkgdesc="Professional-grade cinematic Matrix rain renderer for serious terminal environments"

pkgver=100.2.1
pkgrel=1
_gitversion=v${pkgver}

_cpu=v3
_libc=musl

arch=('x86_64')
_barch=("linux-amd64-${_cpu}-${_libc}")

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('AGPL-3.0-only' 'Commercial')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

depends=('curl')

options=('!strip')

_asset="${_gitname}-${_gitversion}-${_barch[0]}.tar.gz"

source_x86_64=("${_ghurl}/releases/download/${_gitversion}/${_asset}"{,.b3sum,.sha512sum,.shake256})
sha256sums_x86_64=('7c90a91058c8366c4695e5889f91a33196924853b74c1fe5df3390ae714f520f'
                   'cd6a88ef732acdb1e13779214c98245389a1be8caa7cb6f302a2490873fcefc9'
                   '2dc079d7fc5168cfc6e85511701e5f17aba54c4b2e78224d087a0b6cf1dc886a'
                   'b8b496722efe53288fe0f72c06209edae3b4cf8cec969c324534f587e66c09e4')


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

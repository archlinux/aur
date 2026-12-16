# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: rezky_nightky <oxyzenQ@proton.me>

_gitauthor=oxyzenQ-systems
_gitname=cosmostrix
_appname=${_gitname}
pkgname=${_gitname}-bin
pkgdesc="Professional-grade cinematic Matrix rain renderer for serious terminal environments"

pkgver=100.3.0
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
sha256sums_x86_64=('f9bc36700ac37387e0f48fa232e446d663686d6cfb6e1a2b83dfbdb883d11008'
                   '9860e44213ec48f05023f3b8d0211d52b26a2d0dd455c47cdd0651e5f6bbf275'
                   '200a4d89e01a3e8f6f06d5cfcafc37f45468ebf8ed5e7a52efbe31e25b4d98ee'
                   '26c68cab186d6e998e55565e31f9ea9b347adfea982d69af72aaf135e1f0af03')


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

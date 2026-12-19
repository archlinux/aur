# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: rezky_nightky <oxyzenQ@proton.me>

_gitauthor=oxyzenQ-systems
_gitname=cosmostrix
_appname=${_gitname}
pkgname=${_gitname}-bin
pkgdesc="Professional-grade cinematic Matrix rain renderer for serious terminal environments"

pkgver=100.3.3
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
sha256sums_x86_64=('e36f79eae68e99cd44293d274407fbc23dea03701f46d67fecc701e0d1c1e4c5'
                   '14a2ba4d17577583bbef9319efd4461ac003ad8326a05eaa05cbecb67b779bee'
                   'f0c3a7141c1f2745c8fd0bc359c74e0ca4a7f81cc4c94c34440b179f0d374b50'
                   '5d346666727df2be05d3200a12117aa75826e88d08add83e6fdf46252ad94f90')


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

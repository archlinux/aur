# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: rezky_nightky <oxyzenQ@proton.me>

_gitauthor=oxyzenQ-systems
_gitname=cosmostrix
_appname=${_gitname}
pkgname=${_gitname}-bin
pkgdesc="Professional-grade cinematic Matrix rain renderer for serious terminal environments"

pkgver=100.4.0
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
sha256sums_x86_64=('f5254488e0aeaf9bf0be1addaad56ce20deb25579f1d53cf62b0de412b9791f0'
                   'b47fe04fdf444ef7b9fd7e3d2a639eca04ac834e3db750edb6d549a6d7f09d15'
                   '42c04db129537d4c24bf928041f7265ae301741a6c7628779bfc33716648cb47'
                   '5641e91b82bd08aaa5c8e6894e791eef738730b5edb5517df53af609aeec6405')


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

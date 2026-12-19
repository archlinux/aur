# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=oxyzenQ-systems
_gitname=zylaxion
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Keyboard sound for Linux, decided in the kernel, synthesized in pure math. A passive eBPF input tap hears every keystroke; the zero-sample procedural engine voices it. Boring and stealth."

pkgver=80.7.4
pkgrel=1
_gitversion=v${pkgver}

_cpu=v3
_libc=gnu

arch=('x86_64')
_barch=("linux-amd64-${_cpu}-${_libc}")

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('AGPL-3.0-only' 'LicenseRef-Commercial')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

_asset="${_gitname}-${_gitversion}-${_barch[0]}.tar.gz"

source_x86_64=("${_ghurl}/releases/download/${_gitversion}/${_asset}"{,.b3sum,.sha512sum,.shake256})
sha256sums_x86_64=('40befdc3f5473bc18d7fc1df0c0b0be96371c9471f1f61c672cff4df453dfccf'
                   'de076e110799a5cba41d10207058bfb89dbba3475b471cb945805ff683ea76ee'
                   '00eb12996bc1174e5df30c2ef27951b5571cbe0b0fdb200d111c8f07ac7c253f'
                   '0d165e015400c740380dcdad4a84f2edc32535d98e40e6e527b258b4e3a4eb36')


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
	cd "${srcdir}/" || exit

	install -Dm755 "${_appname}" "${pkgdir}/usr/bin/${_appname}"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

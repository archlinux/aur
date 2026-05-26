# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=oxyzenQ-systems
_gitname=zylaxion
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Keyboard sound for Linux, decided in the kernel, synthesized in pure math. A passive eBPF input tap hears every keystroke; the zero-sample procedural engine voices it. Boring and stealth."

pkgver=80.7.3
pkgrel=1
_gitversion=v${pkgver}

_cpu=v3
_libc=gnu

arch=('x86_64')
_barch=("linux-amd64-${_cpu}-${_libc}")

_ghurl="https://github.com/${_gitauthor}/${_gitname}"
_ghurlraw="https://raw.githubusercontent.com/${_gitauthor}/${_gitname}/${_gitversion}"
url=${_ghurl}

license=('GPL-3.0-only')

provides=("${_appname}")
conflicts=("${pkgname%-bin}")

options=('!strip')

_asset="${_gitname}-${_gitversion}-${_barch[0]}.tar.gz"

source_x86_64=("${_ghurl}/releases/download/${_gitversion}/${_asset}"{,.b3sum,.sha512sum,.shake256})
sha256sums_x86_64=('08035a7918e9c5a8528c34c799384962b89d9a3061c104b35739d6acb5d270fb'
                   'b91fdb458eb4b2ccc66201aa138f10062589275fe7b681fd5d99baa3cd7d6a3a'
                   '3b82ba4c0207f3eb3f61c2b84974ab63d049b687b3ff3ff890682dd3336636b6'
                   'c07384b24ba9bc5264d7aef31c0508afe18d55dbad73fc32c9b0cd921ab715a5')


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

# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=oxyzenQ-systems
_gitname=zejtron
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Read-only evidence ledger for the Linux host. Native kernel readers, eBPF event windows, zero external wrappers. Boring and serious."

pkgver=80.8.1
pkgrel=1
_gitversion=v${pkgver}

_cpu=v3
_libc=musl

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

source=("USAGE-${pkgver}.md::${_ghurlraw}/docs/USAGE.md")
source_x86_64=("${_ghurl}/releases/download/${_gitversion}/${_asset}"{,.b3sum,.sha512sum,.shake256})
sha256sums=('4834e741f499b8fbf4113aa9c48e6427c2061e853d0ee9561ebd23f524f13b2b')
sha256sums_x86_64=('134af2e48fc6fc0682584ff20d56dd390edf133bf206a59f1956e75ecb3d1366'
                   '539cfb48ee3b93522636dbc5bd114b8aef3fc162b0e9e2868c7d1fa8c851c9df'
                   'ca13f961a9a5ccf324699eb64cdaab940e2ec1fa435df81cf9e652da1c5f670c'
                   '6a647923930bacc7f32dcd88e2162d1fbc1da2c69c9eab5e07d0d0c92a375add')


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
	install -Dm644 "USAGE-${pkgver}.md" "${pkgdir}/usr/share/doc/${pkgname}/USAGE.md"

	install -Dm644 "LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

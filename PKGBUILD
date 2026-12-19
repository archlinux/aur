# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=oxyzenQ-systems
_gitname=zejtron
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Read-only evidence ledger for the Linux host. Native kernel readers, eBPF event windows, zero external wrappers. Boring and serious."

pkgver=80.9.0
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

options=('!strip')

_asset="${_gitname}-${_gitversion}-${_barch[0]}.tar.gz"

source=("USAGE-${pkgver}.md::${_ghurlraw}/docs/USAGE.md")
source_x86_64=("${_ghurl}/releases/download/${_gitversion}/${_asset}"{,.b3sum,.sha512sum,.shake256})
sha256sums=('9ea49452ae18c48921a457767ef02698ae0632ea3ce7496ed22c4aad1c650567')
sha256sums_x86_64=('5021f281daf55feb7bc6b39c0792a8f7a7bc6f4aa19ee0b9d66f76503631c73d'
                   '899644d429651b7cdcc94a4dcabed92ff9c7a8cc3ac74e35585158eeee330cca'
                   'bb9e4c687ebe299b17844018864a140b1b25684c26e3fcda6af9e3957d610356'
                   'cfe4ad4463304e0a4029fc961e81560d67dd5c7212341ddf40388f613e66546c')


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

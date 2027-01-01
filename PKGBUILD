# Maintainer: Rafael Dominiquini <rafaeldominiquini at gmail dot com>

_gitauthor=oxyzenQ-systems
_gitname=zejtron
_appname=${_gitname}
pkgname=${_appname}-bin
pkgdesc="Read-only evidence ledger for the Linux host. Native kernel readers, eBPF event windows, zero external wrappers. Boring and serious."

pkgver=80.10.1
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
sha256sums=('be608d1b68e1e0f8b85a111dda6a23ccbfadc9b0c1c1e5fc63681c6ac73b9a48')
sha256sums_x86_64=('df1b0551596736e110a201f765f97db968518a14e36b4af070b0d65c23bc19c3'
                   '6680c1e278d60bd09f7e6bbdfe1625c7c542953ab6bfe816b3096faf4e1fff00'
                   '02cb7b092f271b79fa55c2339c52f1758630074151246e20c85b06bb223daac6'
                   '52690ea5bce96b75e8a2502e514499666c88b067c5322571f711579854f98c1a')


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

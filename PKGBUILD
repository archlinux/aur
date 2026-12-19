# Maintainer: 5unekku <swagalicious@awesomsauce.net>
_pkgname=typescript
pkgname=${_pkgname}-bin
pkgver=7.1.2
pkgrel=1
pkgdesc="TypeScript is a superset of JavaScript that compiles to clean JavaScript output."
arch=("armv7h" "aarch64" "loong64" "mips64el" "ppc64" "riscv64" "s390x" "x86_64")
url="https://www.typescriptlang.org/"
license=('Apache-2.0')
groups=()
depends=()
makedepends=()
checkdepends=()
optdepends=()
provides=("typescript")
conflicts=("typescript")
replaces=()
backup=()
options=()
install=
changelog=
source=()
noextract=()
sha256sums=()
validpgpkeys=("BC528686B50D79E339D3721CEB3E94ADBE1229CF")

source_armv7h=("${_pkgname}-linux-arm.tgz::https://github.com/microsoft/TypeScript/releases/download/v7.1.2/${_pkgname}-linux-arm.tgz")
sha256sums_armv7h=("58bb5e65ebb43a4f432761db26c13c1eb0ac9e4bdc6db7710dd5ca9b47cf9bca")

source_aarch64=("${_pkgname}-linux-arm64.tgz::https://github.com/microsoft/TypeScript/releases/download/v7.1.2/${_pkgname}-linux-arm64.tgz")
sha256sums_aarch64=("4a04ab4ee5df406b2de7fa09e8c32bdb6992d759cb7d646e176e19bbd8f2d7ea")

source_loong64=("${_pkgname}-linux-loong64.tgz::https://github.com/microsoft/TypeScript/releases/download/v7.1.2/${_pkgname}-linux-loong64.tgz")
sha256sums_loong64=("1ee801b9a3f52c833a636e6431293a3b810df94db02c6cc3f08edd1cd7bc6bff")

source_mips64el=("${_pkgname}-linux-mips64el.tgz::https://github.com/microsoft/TypeScript/releases/download/v7.1.2/${_pkgname}-linux-mips64el.tgz")
sha256sums_mips64el=("2beba33f74db5015e4666a97e0f47d5a4edcfffbee67d7e26de63a1c613af3c3")

source_ppc64=("${_pkgname}-linux-ppc64.tgz::https://github.com/microsoft/TypeScript/releases/download/v7.1.2/${_pkgname}-linux-ppc64.tgz")
sha256sums_ppc64=("c89a34e93d4e00da159b8f44b6ec9f654cb0aad0ae47cae70c4a2dc9c7a876cc")

source_riscv64=("${_pkgname}-linux-riscv64.tgz::https://github.com/microsoft/TypeScript/releases/download/v7.1.2/${_pkgname}-linux-riscv64.tgz")
sha256sums_riscv64=("5055d242fc5df76bafe87cb4972b0cb734eee99340b58ac234b077a611f7fe6d")

source_s390x=("${_pkgname}-linux-s390x.tgz::https://github.com/microsoft/TypeScript/releases/download/v7.1.2/${_pkgname}-linux-s390x.tgz")
sha256sums_s390x=("934bb8296fd2daa8ea9d1c5daa0ff4fa399fb07b2c0c0244d83d6e8de70b5f0c")

source_x86_64=("${_pkgname}-linux-x64.tgz::https://github.com/microsoft/TypeScript/releases/download/v7.1.2/${_pkgname}-linux-x64.tgz")
sha256sums_x86_64=("aebf2043dea481bfe914e5c5243c3cd988ab3b390a412340de0f96583938e866")

prepare() {
	# verify against the microsoft key (fetched by full fingerprint) in a throwaway keyring, so the user's own is untouched
	export GNUPGHOME="${srcdir}/gnupg"
	install -dm700 "${GNUPGHOME}"
	gpg --batch --keyserver hkps://keyserver.ubuntu.com --recv-keys "${validpgpkeys[0]}"
	gpg --batch --status-fd 1 --verify "${srcdir}/package/lib/tsc.sig" "${srcdir}/package/lib/tsc" | grep -q "^\[GNUPG:\] VALIDSIG ${validpgpkeys[0]}"
}

package() {
	cd "${srcdir}/package"
	install -Dm755 lib/tsc "${pkgdir}/usr/lib/${_pkgname}/tsc"
	install -m644 lib/*.d.ts -t "${pkgdir}/usr/lib/${_pkgname}/"

	install -d "${pkgdir}/usr/bin"
	ln -s "/usr/lib/${_pkgname}/tsc" "${pkgdir}/usr/bin/tsc"

	install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

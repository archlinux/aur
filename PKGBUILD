# shellcheck disable=SC2034,SC2154,SC2164
# Maintainer: Energetix/Dark Nebula <https://github.com/Jobanny-Friki>

pkgname=paper-age-bin
pkgver=1.6.1
pkgrel=1
pkgdesc="Easy and secure paper backups of secrets via encrypted QR code (Pre-compiled binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/matiaskorhonen/paper-age"
license=('MIT')
provides=('paper-age')
conflicts=('paper-age')
depends=()
_source_template="https://github.com/matiaskorhonen/paper-age/releases/download/v${pkgver}"
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::$_source_template/paper-age-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::$_source_template/paper-age-aarch64-unknown-linux-gnu.tar.gz")

sha256sums_x86_64=('5102a8d10a394bab4de34791cef037bd9b012c3ccf424b90491f6016380c1271')
sha256sums_aarch64=('f66607802bc0d5b6f6c32afc8c8a93d8c553f09235aba0be05bd6e86df45fec1')

package() {
	cd "${srcdir}"

	install -Dm755 "paper-age" "${pkgdir}/usr/bin/paper-age"

	install -Dm644 "LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE.txt"
	install -Dm644 "IBMPlexMono-LICENSE.txt" "${pkgdir}/usr/share/licenses/${pkgname}/IBMPlexMono-LICENSE.txt"

	install -Dm644 "man/paper-age.1" "${pkgdir}/usr/share/man/man1/paper-age.1"

	install -Dm644 "completion/paper-age.bash" "${pkgdir}/usr/share/bash-completion/completions/paper-age"
	install -Dm644 "completion/paper-age.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/paper-age.fish"
	install -Dm644 "completion/_paper-age" "${pkgdir}/usr/share/zsh/site-functions/_paper-age"

	install -Dm644 "README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}

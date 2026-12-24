# Maintainer: Pando85 <pando855@gmail.com>
_pkgname=passless
pkgname="${_pkgname}-bin"
pkgver=0.34.0
pkgrel=1
pkgdesc="Virtual FIDO2 device and client FIDO 2 utility. Passkeys made easy."
arch=('x86_64' 'aarch64')
url="https://github.com/pando85/passless"
license=('GPL')
install=passless.install
depends=('gcc-libs')
provides=("${_pkgname}")
conflicts=("${_pkgname}")

source=("passless-${pkgver}.tar.gz::https://github.com/pando85/passless/archive/refs/tags/v${pkgver}.tar.gz"
        "https://github.com/pando85/passless/releases/download/v${pkgver}/passless-completions-${pkgver}.tar.gz"
        "passless.install")
sha256sums=('SKIP'
            'SKIP'
            'SKIP')
source_x86_64=("https://github.com/pando85/passless/releases/download/v${pkgver}/passless-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('364c252d37fda54e2d46b867d55c25deb1dd169f94acc8fb3ef48d952b12aa14')
source_aarch64=("https://github.com/pando85/passless/releases/download/v${pkgver}/passless-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('f4ab561418c9c8ae9d81c0ff01756cb0050e1939b3c49017ee2f884f86676522')

package() {
	install -Dm755 passless "${pkgdir}/usr/bin/passless"
	install -Dm755 passless-git-sync "${pkgdir}/usr/bin/passless-git-sync"
	install -Dm755 sign-proxy "${pkgdir}/usr/bin/sign-proxy"
	install -Dm755 agent-prompt-probe "${pkgdir}/usr/bin/agent-prompt-probe"
	install -Dm755 raa-gateway "${pkgdir}/usr/bin/raa-gateway"

	# Install shell completions (the tarball is required, fail if any file is missing)
	install -Dm0644 passless.bash \
		"${pkgdir}/usr/share/bash-completion/completions/passless"
	install -Dm0644 passless.fish \
		"${pkgdir}/usr/share/fish/vendor_completions.d/passless.fish"
	install -Dm0644 _passless \
		"${pkgdir}/usr/share/zsh/site-functions/_passless"
	install -Dm0644 passless.elv \
		"${pkgdir}/usr/share/elvish/lib/passless.elv"

	install -Dm0644 "passless-${pkgver}/contrib/systemd/passless.service" \
		"${pkgdir}/usr/lib/systemd/user/passless.service"
	install -Dm0644 "passless-${pkgver}/contrib/udev/90-passless.rules" \
		"${pkgdir}/usr/lib/udev/rules.d/90-passless.rules"
	install -Dm0644 "passless-${pkgver}/contrib/sysusers.d/passless.conf" \
		"${pkgdir}/usr/lib/sysusers.d/passless.conf"
	install -Dm0644 "passless-${pkgver}/contrib/modules-load.d/fido.conf" \
		"${pkgdir}/etc/modules-load.d/fido.conf"
}

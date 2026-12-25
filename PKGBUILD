# Maintainer: Pando85 <pando855@gmail.com>
_pkgname=passless
pkgname="${_pkgname}-bin"
pkgver=0.35.1
pkgrel=1
pkgdesc="Virtual FIDO2 device and client FIDO 2 utility. Passkeys made easy."
arch=('x86_64' 'aarch64')
url="https://github.com/pando85/passless"
license=('GPL')
install=passless.install
depends=('gcc-libs'
         'glibc'
         'systemd-libs'
         'tpm2-tss'
         'zlib')
provides=("${_pkgname}")
conflicts=("${_pkgname}")

source=("passless-${pkgver}.tar.gz::https://github.com/pando85/passless/archive/refs/tags/v${pkgver}.tar.gz"
        "https://github.com/pando85/passless/releases/download/v${pkgver}/passless-completions-${pkgver}.tar.gz"
        "passless.install")
sha256sums=('SKIP'
            'SKIP'
            'SKIP')
source_x86_64=("https://github.com/pando85/passless/releases/download/v${pkgver}/passless-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('357c757ae161f9bc0381e34b0da73ce735e4cd15e6ab83bcaeb070852fdbb76c')
source_aarch64=("https://github.com/pando85/passless/releases/download/v${pkgver}/passless-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_aarch64=('20950803470e5ce7f0d96b9da26a8020899015bd55a879a438fd8374dbd01927')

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

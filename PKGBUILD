# Maintainer: Adria <adria@lightpanda.io>
pkgname=lightpanda-bin
pkgver=1.0.11
pkgrel=1
pkgdesc="The headless browser designed for AI and data scripting"
arch=('x86_64' 'aarch64')
url="https://github.com/lightpanda-io/browser"
license=('AGPL-3.0-only')
provides=('lightpanda')
conflicts=('lightpanda')
depends=('glibc')

source_x86_64=("${pkgname}-${pkgver}-x86_64::https://github.com/lightpanda-io/browser/releases/download/${pkgver}/lightpanda-x86_64-linux")
source_aarch64=("${pkgname}-${pkgver}-aarch64::https://github.com/lightpanda-io/browser/releases/download/${pkgver}/lightpanda-aarch64-linux")

sha256sums_x86_64=('8734662871929c56651670a4ce382d5a08e8aa701db5cff333fff8296a1ec120')
sha256sums_aarch64=('8b0f4797f8a9f90bcfa8e76b7bf05603395df282cd9fd171df0d522a792de43e')

package() {
    install -Dm755 "${srcdir}/${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/lightpanda"

    # The completion scripts take the command name from argv[0], so generate
    # them from the installed "lightpanda" binary.
    local lp="${pkgdir}/usr/bin/lightpanda"
    install -dm755 "${pkgdir}/usr/share/bash-completion/completions" \
                   "${pkgdir}/usr/share/zsh/site-functions" \
                   "${pkgdir}/usr/share/fish/vendor_completions.d"
    "$lp" completion bash > "${pkgdir}/usr/share/bash-completion/completions/lightpanda"
    "$lp" completion zsh  > "${pkgdir}/usr/share/zsh/site-functions/_lightpanda"
    "$lp" completion fish > "${pkgdir}/usr/share/fish/vendor_completions.d/lightpanda.fish"
}

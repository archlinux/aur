# Maintainer: Adria <adria@lightpanda.io>
pkgname=lightpanda-bin
pkgver=1.0.10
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

sha256sums_x86_64=('72b2d02b9deddbd168e9aef5ee57636fd016585413d26f6d5846d48944343e82')
sha256sums_aarch64=('3e48324f29e8894e37794f32d6169b8f5a69bbbeda4744389f8511f0ce6c1260')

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

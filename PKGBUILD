# Maintainer: Adria <adria@lightpanda.io>
pkgname=lightpanda-bin
pkgver=1.0.12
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

sha256sums_x86_64=('a7b96c2317f02e88c268587a1907834b88dcb89705d402bdd8928620202cb060')
sha256sums_aarch64=('5f2032e915e9793f12a0c197d60e78853784061b4fd1913f0ea212ad4c07b274')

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

# Maintainer: Adria <adria@lightpanda.io>
pkgname=lightpanda-bin
pkgver=1.0.8
pkgrel=2
pkgdesc="The headless browser designed for AI and data scripting"
arch=('x86_64' 'aarch64')
url="https://github.com/lightpanda-io/browser"
license=('AGPL-3.0-only')
provides=('lightpanda')
conflicts=('lightpanda')
depends=('glibc')

source_x86_64=("${pkgname}-${pkgver}-x86_64::https://github.com/lightpanda-io/browser/releases/download/${pkgver}/lightpanda-x86_64-linux")
source_aarch64=("${pkgname}-${pkgver}-aarch64::https://github.com/lightpanda-io/browser/releases/download/${pkgver}/lightpanda-aarch64-linux")

sha256sums_x86_64=('7352e539aa1e2f86355a1e29f07c93f39567302f183f0bc2ec36ffc6f1792eaa')
sha256sums_aarch64=('9f43f78b8737c4ac37b031a48b2943a9d81680a2c54bdca91d3db21517a981c8')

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

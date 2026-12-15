# Maintainer: Twilight0 <twilight0@vivaldi.net>
pkgname=gemini-api-cli-bin
pkgver=0.7.0
pkgrel=1
pkgdesc="Official command-line interface for the Google Gemini API (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/google-gemini/gemini-api-cli"
license=('Apache-2.0')
provides=('gemini-api-cli=${pkgver}' 'gemini-api=${pkgver}')
conflicts=('gemini-api-cli' 'gemini-api')
options=('!strip')

source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::https://github.com/google-gemini/gemini-api-cli/releases/download/v${pkgver}/gemini-api_Linux_x86_64.tar.gz")
sha256sums_x86_64=('fa328d2e0118f71cf0dbc03b049577a2d7d47ed498fac9d2f1460ebf31e0cabd')

source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::https://github.com/google-gemini/gemini-api-cli/releases/download/v${pkgver}/gemini-api_Linux_arm64.tar.gz")
sha256sums_aarch64=('4b496e8c4a0f88c1ba389d71dbe6bc7ff4177fe855d799b7968220fd5ef98856')

package() {
    cd "${srcdir}"

    # Install main binary and convenience symlink
    install -Dm755 gemini-api "${pkgdir}/usr/bin/gemini-api"
    ln -s gemini-api "${pkgdir}/usr/bin/gemini-api-cli"

    # Install documentation and license
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    # Generate and install shell completions if running on native architecture
    if [[ "$CARCH" == "x86_64" && "$(uname -m)" == "x86_64" ]] || [[ "$CARCH" == "aarch64" && "$(uname -m)" =~ (aarch64|arm64) ]]; then
        "${srcdir}/gemini-api" completion bash > "${srcdir}/completion.bash"
        "${srcdir}/gemini-api" completion zsh > "${srcdir}/completion.zsh"
        "${srcdir}/gemini-api" completion fish > "${srcdir}/completion.fish"

        install -Dm644 "${srcdir}/completion.bash" "${pkgdir}/usr/share/bash-completion/completions/gemini-api"
        ln -s gemini-api "${pkgdir}/usr/share/bash-completion/completions/gemini-api-cli"

        install -Dm644 "${srcdir}/completion.zsh" "${pkgdir}/usr/share/zsh/site-functions/_gemini-api"
        ln -s _gemini-api "${pkgdir}/usr/share/zsh/site-functions/_gemini-api-cli"

        install -Dm644 "${srcdir}/completion.fish" "${pkgdir}/usr/share/fish/vendor_completions.d/gemini-api.fish"
        ln -s gemini-api.fish "${pkgdir}/usr/share/fish/vendor_completions.d/gemini-api-cli.fish"
    fi
}

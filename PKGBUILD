# Maintainer: Zadkiel AHARONIAN <hello@zadkiel.fr>
# Repository: https://github.com/aslafy-z/aur-packages

pkgname=kprompt-bin
pkgver=1.4.0 # renovate: datasource=github-releases depName=kprompt packageName=kprompt/kprompt
pkgrel=1
pkgdesc='AI Kubernetes CLI: natural language to a reviewable plan, applied after approval'
arch=('x86_64' 'aarch64')
url='https://kprompt.ai'
license=('Apache-2.0')
provides=("kprompt=${pkgver}")
conflicts=('kprompt')
optdepends=('helm: plan Helm chart installs and upgrades')
options=('!strip' '!debug')
# The release archives omit the NOTICE file, which Apache-2.0 section 4(d)
# requires redistributions to carry, so it is fetched from the tag directly.
source=("kprompt-${pkgver}-NOTICE::https://raw.githubusercontent.com/kprompt/kprompt/v${pkgver}/NOTICE")
source_x86_64=("https://github.com/kprompt/kprompt/releases/download/v${pkgver}/kprompt_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("https://github.com/kprompt/kprompt/releases/download/v${pkgver}/kprompt_${pkgver}_linux_arm64.tar.gz")
sha256sums=('3513bb19225b1e4d2f6ee1f8e5247b62063cefc71bd513beef65afc1e0f39150')
sha256sums_x86_64=('09aaf13c627c8ff2b9dd48c804631c3a2c4cd9abe400e8c985515a120834ac09')
sha256sums_aarch64=('2ddb0f29043972a56e9eed92ac2e8fa70305eb87e932093078700132d9096726')

package() {
    install -D -m755 "${srcdir}/kprompt" "${pkgdir}/usr/bin/kprompt"

    install -D -m644 "${srcdir}/LICENSE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -D -m644 "${srcdir}/kprompt-${pkgver}-NOTICE" \
        "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
    install -D -m644 "${srcdir}/README.md" \
        "${pkgdir}/usr/share/doc/${pkgname}/README.md"

    local _shell
    for _shell in bash zsh fish; do
        "${srcdir}/kprompt" completion "${_shell}" > "${srcdir}/completion.${_shell}"
    done

    install -D -m644 "${srcdir}/completion.bash" \
        "${pkgdir}/usr/share/bash-completion/completions/kprompt"
    install -D -m644 "${srcdir}/completion.zsh" \
        "${pkgdir}/usr/share/zsh/site-functions/_kprompt"
    install -D -m644 "${srcdir}/completion.fish" \
        "${pkgdir}/usr/share/fish/vendor_completions.d/kprompt.fish"
}

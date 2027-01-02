# Maintainer: meanlint@outlook.com
pkgname=steam-tool-manager-bin
_pkgname=steam-tool-manager
pkgver=4.4.0
pkgrel=1
_bincommit=cf7527f13e6cebcfbb0f65d35720038585362a37
pkgdesc="Steam Tool Manager (stm) - Linux x86-64 manager for AceSLS SLSsteam"
arch=('x86_64')
url="https://gitlab.com/stmproject/stm"
license=('AGPL-3.0-or-later')
depends=('7zip' 'sh')
optdepends=(
    'steam: native Steam client support'
    'flatpak: Steam Flatpak support'
    'libnotify: desktop update and status notifications'
)
provides=("${_pkgname}=${pkgver}")
conflicts=("${_pkgname}" 'stm')
options=('!strip' '!debug')
install="${pkgname}.install"
source=("stm-${pkgver}::${url}/-/raw/${_bincommit}/stm-linux-amd64")
sha256sums=('46249cae29155ef7586a21cbf5fa2727fd68e8ce6586d0a826711a1cfb193d85')

check() {
    chmod 0755 "${srcdir}/stm-${pkgver}"
    local version_output
    version_output="$(STM_NO_SELF_UPDATE=1 "${srcdir}/stm-${pkgver}" version)"
    if [[ "${version_output}" != *"${pkgver}"* ]]; then
        printf 'Expected stm version %s, got:\n%s\n' "${pkgver}" "${version_output}" >&2
        return 1
    fi
}

package() {
    install -Dm755 "${srcdir}/stm-${pkgver}" "${pkgdir}/usr/lib/${_pkgname}/stm"

    install -dm755 "${pkgdir}/usr/bin"
    cat <<'EOF' > "${pkgdir}/usr/bin/stm"
#!/bin/sh
export STM_NO_SELF_UPDATE="${STM_NO_SELF_UPDATE:-1}"
exec /usr/lib/steam-tool-manager/stm "$@"
EOF
    chmod 0755 "${pkgdir}/usr/bin/stm"

    install -dm755 \
        "${pkgdir}/usr/share/bash-completion/completions" \
        "${pkgdir}/usr/share/zsh/site-functions" \
        "${pkgdir}/usr/share/fish/vendor_completions.d"

    STM_NO_SELF_UPDATE=1 "${pkgdir}/usr/lib/${_pkgname}/stm" completion bash \
        > "${pkgdir}/usr/share/bash-completion/completions/stm"
    STM_NO_SELF_UPDATE=1 "${pkgdir}/usr/lib/${_pkgname}/stm" completion zsh \
        > "${pkgdir}/usr/share/zsh/site-functions/_stm"
    STM_NO_SELF_UPDATE=1 "${pkgdir}/usr/lib/${_pkgname}/stm" completion fish \
        > "${pkgdir}/usr/share/fish/vendor_completions.d/stm.fish"

    chmod 0644 \
        "${pkgdir}/usr/share/bash-completion/completions/stm" \
        "${pkgdir}/usr/share/zsh/site-functions/_stm" \
        "${pkgdir}/usr/share/fish/vendor_completions.d/stm.fish"
}

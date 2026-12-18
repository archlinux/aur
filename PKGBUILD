# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=claude-p-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Drop-in replacement for claude -p using an in-process PTY session'
arch=('x86_64' 'aarch64')
url='https://github.com/smithersai/claude-p'
license=('MIT')
depends=('claude-code')
provides=('claude-p')
conflicts=('claude-p')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('fdf065edce7ef318e3641c948d476a516e7a7aa89b5f2aba9401af294108fbb8')
sha256sums_x86_64=('d0d03503a61ca45e53ab9a7e5e31c07f21ef15e0dbbfd908044df28121289440')
sha256sums_aarch64=('afa3b654e1cecc84ab668ff929c477d763227922437d0b39012bee356bcbbf4d')
source_x86_64=("claude-p-${pkgver}-linux-x64.gz::${url}/releases/download/v${pkgver}/claude-p-linux-x64.gz")
source_aarch64=("claude-p-${pkgver}-linux-arm64.gz::${url}/releases/download/v${pkgver}/claude-p-linux-arm64.gz")
noextract=("claude-p-${pkgver}-linux-x64.gz"
           "claude-p-${pkgver}-linux-arm64.gz")

latestver() {
    gh api --paginate repos/smithersai/claude-p/releases --jq \
        '.[] | select(.prerelease == false and .draft == false) | .tag_name' |
        sed -nE 's/^v([0-9]+(\.[0-9]+)*)$/\1/p' | sort -V | tail -1
}

package() {
    local _asset

    case "${CARCH}" in
        x86_64) _asset="claude-p-${pkgver}-linux-x64.gz" ;;
        aarch64) _asset="claude-p-${pkgver}-linux-arm64.gz" ;;
    esac

    gzip -dc "${_asset}" > claude-p
    install -Dm755 claude-p "${pkgdir}/usr/bin/claude-p"
    strip "${pkgdir}/usr/bin/claude-p"
    install -Dm644 "claude-p-${pkgver}/README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
    install -Dm644 "claude-p-${pkgver}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

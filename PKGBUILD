# Maintainer: Ulises Jeremias Cornejo Fandos <ulisescf.24@gmail.com>
# Native V binary plus its SHA-256-pinned offline resources from GitHub Releases.
pkgname=agent-toolkit-bin
pkgver=1.52.0
pkgrel=1
pkgdesc="Composable AI agent toolkit — native V CLI (prebuilt GitHub Release binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/ulises-jeremias/agent-toolkit"
license=('MIT')
provides=('agent-toolkit')
conflicts=('agent-toolkit')
options=('!strip')
resource_bundle_required=1
source_x86_64=("agent-toolkit-1.52.0-linux-x86_64.tar.gz::https://github.com/ulises-jeremias/agent-toolkit/releases/download/v1.52.0/agent-toolkit-1.52.0-linux-x86_64.tar.gz")
source_aarch64=("agent-toolkit-1.52.0-linux-arm64.tar.gz::https://github.com/ulises-jeremias/agent-toolkit/releases/download/v1.52.0/agent-toolkit-1.52.0-linux-arm64.tar.gz")
sha256sums_x86_64=('4b2fcad09691269a92445f4a0d565367aa57be37f3a57c1b4f93384a2c7d9cc9')
sha256sums_aarch64=('4bfa98f229a77f44dd553c6139c3251b19eecb340230d6541436a3891f376ecc')

package() {
    install -Dm755 "${srcdir}/agent-toolkit" "${pkgdir}/usr/bin/agent-toolkit"
    if [[ "${resource_bundle_required}" == "1" && ! -f "${srcdir}/embedded_data.bundle.gz" ]]; then
        echo "standalone release archive is missing its offline resource bundle" >&2
        return 1
    fi
    if [[ -f "${srcdir}/embedded_data.bundle.gz" ]]; then
        install -Dm644 "${srcdir}/embedded_data.bundle.gz" \
            "${pkgdir}/usr/share/agent-toolkit/data/embedded_data.bundle.gz"
        install -Dm644 "${srcdir}/LICENSE" \
            "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    fi
}

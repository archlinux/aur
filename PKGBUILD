# SPDX-License-Identifier: Apache-2.0
# Maintainer: Kaz Walker <me@kazatron.com>
pkgname=nexus-virt-tailscale
pkgver=0.1.0
pkgrel=1
pkgdesc='Tailscale and Headscale VPN subnet-routing plugin helper for Nexus'
arch=('x86_64' 'aarch64')
url='https://github.com/Work-Fort/Nexus'
license=('Apache-2.0')
depends=('tailscale')
makedepends=('go')
optdepends=('nexus-virt: Nexus VM and cluster scheduler daemon')
source=("${url}/archive/refs/tags/vpn-tailscale-v${pkgver}.tar.gz")
sha256sums=('7adf402e551100b35b080c74340ce736b3ee5ab780974f8ae3789dbc6726557b')

build() {
    cd "Nexus-vpn-tailscale-v${pkgver}/vpn-tailscale"
    export CGO_ENABLED=0
    go build -trimpath -ldflags "-s -w -X main.Version=${pkgver}-aur" \
        -o nexus-vpn-tailscale ./cmd/nexus-vpn-tailscale
}

package() {
    cd "Nexus-vpn-tailscale-v${pkgver}/vpn-tailscale"
    install -Dm755 nexus-vpn-tailscale "${pkgdir}/usr/lib/nexus/nexus-vpn-tailscale"
    install -Dm644 ../LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

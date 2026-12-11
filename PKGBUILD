# SPDX-License-Identifier: Apache-2.0
# Maintainer: Kaz Walker <me@kazatron.com>
pkgname=nexus-virt-amdgpu-clocks
pkgver=0.1.0
pkgrel=1
pkgdesc='Privileged AMD GPU clock control plugin helper for Nexus'
arch=('x86_64' 'aarch64')
url='https://github.com/Work-Fort/Nexus'
license=('Apache-2.0')
makedepends=('go')
optdepends=('nexus-virt: Nexus VM and cluster scheduler daemon')
source=("${url}/archive/refs/tags/amdgpu-clocks-v${pkgver}.tar.gz")
sha256sums=('fb099226c1135cd5f0c847c3badce7ba6869ff4b90ecae7d5c1a7dfb7bcceb1e')

build() {
    cd "Nexus-amdgpu-clocks-v${pkgver}/amdgpu-clocks"
    export CGO_ENABLED=0
    go build -trimpath -ldflags "-s -w -X main.Version=${pkgver}-aur" \
        -o nexus-amdgpu-clocks ./cmd/nexus-amdgpu-clocks
}

package() {
    cd "Nexus-amdgpu-clocks-v${pkgver}/amdgpu-clocks"
    install -Dm755 nexus-amdgpu-clocks "${pkgdir}/usr/lib/nexus/nexus-amdgpu-clocks"
    install -Dm644 ../LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

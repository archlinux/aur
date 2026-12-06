# Maintainer: czyt <czytcn@gmail.com>
pkgname=ocd-bin
pkgver=0.4.1
pkgrel=1
pkgdesc="CLI for open-compute - self-hosted Cloudflare Workers-compatible platform"
arch=('x86_64' 'aarch64')
url="https://open-compute.dev"
license=('Apache-2.0')
depends=('gcc-libs' 'glibc')
provides=('ocd')
conflicts=('ocd')
source_x86_64=("ocd-v${pkgver}-linux-x64::https://github.com/elliothux/open-compute/releases/download/v${pkgver}/ocd-v${pkgver}-linux-x64")
source_aarch64=("ocd-v${pkgver}-linux-arm64::https://github.com/elliothux/open-compute/releases/download/v${pkgver}/ocd-v${pkgver}-linux-arm64")
sha256sums_x86_64=('bb93d39dca6c8a461b1ab594c3d5510e132af7b3eefa865d2daf753c02bb5c2a')
sha256sums_aarch64=('ebffa3f1476a14e56b8e2e1027cf764d2fc5bf45c4132048e05439778ab6d90f')

package() {
    local _bin="ocd-v${pkgver}-linux-x64"
    [[ "${CARCH}" == "aarch64" ]] && _bin="ocd-v${pkgver}-linux-arm64"

    install -Dm755 "${srcdir}/${_bin}" "${pkgdir}/usr/bin/ocd"
}

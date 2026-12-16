# Maintainer: Cleboost <clement.balarot@gmail.com>
# Contributor: missing-aur project <https://github.com/Cleboost/missing-aur>

pkgname=glitchtip-cli-bin
pkgver=1.1.0
pkgrel=1
pkgdesc="Open source CLI for GlitchTip (precompiled binary)"
url="https://gitlab.com/glitchtip/glitchtip-cli"
arch=("x86_64" "aarch64")
provides=("glitchtip-cli")
conflicts=("glitchtip-cli")
options=("!strip")
license=("MIT")

source_x86_64=("glitchtip-cli-${pkgver}-x86_64::${url}/-/jobs/artifacts/v${pkgver}/raw/artifacts/glitchtip-cli-linux-x86_64?job=build-linux-x86_64")
source_aarch64=("glitchtip-cli-${pkgver}-aarch64::${url}/-/jobs/artifacts/v${pkgver}/raw/artifacts/glitchtip-cli-linux-arm64?job=build-linux-arm64")
sha256sums_x86_64=('530412c57dd0c7586fdbf0d6437f75c9138d31e53d1c8421b096ea227524d798')
sha256sums_aarch64=('153e29f28e9998d90d8d3fcad1d33e5e0d07cf1c3229b7522fee31974716c9b5')

package() {
  install -Dm755 "glitchtip-cli-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/glitchtip-cli"
}


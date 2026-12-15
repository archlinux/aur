# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=donsetch-bin
pkgver=5.7.15
pkgrel=1
pkgdesc="Web fetch, search, crawl and screenshot for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/dondai44423/donsetch"
license=('AGPL-3.0-only')
depends=('gcc-libs' 'glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
optdepends=('bladebro: tier-2 browser for walled pages' 'chromium: screenshot and browser-backed commands')
# Every shipped ELF is already stripped upstream; a strip pass would only
# rewrite the containers and lose byte-identity with upstream's checksums.
options=('!strip' '!debug')

source_x86_64=("${pkgname%-bin}-${pkgver}-linux-x64.tar.gz::${url}/releases/download/v${pkgver}/donsetch-linux-x64.tar.gz")
sha256sums_x86_64=('290237a2b9e9bf7f17d8eb5a2553ec091752ace361d268f23ed2b0d4395ff155')
sha256sums_aarch64=('0f29583e6a8a21fb00a19c0028335f71ff2d9384e557ee9f0a62d4d84c2a7e6c')
source_aarch64=("${pkgname%-bin}-${pkgver}-linux-arm64.tar.gz::${url}/releases/download/v${pkgver}/donsetch-linux-arm64.tar.gz")

latestver() {
  gh api --paginate "repos/dondai44423/donsetch/tags" --jq '.[].name' |
    sed -nE 's/^v([0-9]+(\.[0-9]+)*)$/\1/p' | sort -V | tail -1
}

package() {
  # donsetch loads libonnxruntime.so from the directory of its own executable,
  # resolved through /proc/self/exe, so the real binary lives beside the
  # library and /usr/bin/donsetch is a symlink to it.
  install -Dm755 donsetch "${pkgdir}/usr/lib/donsetch/donsetch"
  install -d "${pkgdir}/usr/bin"
  ln -s ../lib/donsetch/donsetch "${pkgdir}/usr/bin/donsetch"
  # Shipped for x86_64 only: upstream leaves OCR off on aarch64 because the
  # official ONNX Runtime aarch64 prebuilt deadlocks at dlopen.
  if [[ -f libonnxruntime.so ]]; then
    install -Dm644 libonnxruntime.so "${pkgdir}/usr/lib/donsetch/libonnxruntime.so"
  fi
}

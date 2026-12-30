# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=donsetch-bin
pkgver=5.9.2
pkgrel=1
pkgdesc="Web fetch, search, crawl and screenshot for AI agents"
arch=('x86_64' 'aarch64')
url="https://github.com/dondai44423/donsetch"
license=('AGPL-3.0-only')
depends=('libgcc' 'libstdc++' 'glibc')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
optdepends=('bladebro: tier-2 browser for walled pages' 'chromium: screenshot and browser-backed commands')
# Every shipped ELF is already stripped upstream; a strip pass would only
# rewrite the containers and lose byte-identity with upstream's checksums.
options=('!strip' '!debug')

source_x86_64=("${pkgname%-bin}-${pkgver}-linux-x64.tar.gz::${url}/releases/download/v${pkgver}/donsetch-linux-x64.tar.gz")
sha256sums_x86_64=('4aeedb46c9fe60595ca0971e3cf49d549354ffed2d7a0a05bc1ffe836d86da63')
sha256sums_aarch64=('b58752365ea23d39b632a6581c599002584cd980f9950e82a751d34562f3c3c7')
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

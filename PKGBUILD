# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=donsetch-bin
pkgver=5.8.1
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
sha256sums_x86_64=('8b3c5611a9ee2fa7762f7e8289c1cd74deb30a4c52aba65a6815061e6526addb')
sha256sums_aarch64=('f88f53fc698f0d7f283d6f264569d5d490edb5dd4e72fd469b2e3adce0b25696')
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

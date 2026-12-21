# Maintainer: agony <27015 at riseup dot net>

pkgname=bazel-diff-bin
pkgver=87.0.0
pkgrel=1
pkgdesc='Determine impacted Bazel targets between two revisions (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/Tinder/bazel-diff'
license=('BSD-3-Clause')
optdepends=('bazel: generate target hashes of a workspace'
            'git: partial graph hashing and the serve command')
provides=("bazel-diff=${pkgver}")
conflicts=('bazel-diff')
_release="${url}/releases/download/v${pkgver}"
source=("bazel-diff-${pkgver}-LICENSE::https://raw.githubusercontent.com/Tinder/bazel-diff/v${pkgver}/LICENSE")
source_x86_64=("bazel-diff-rust-${pkgver}-x86_64::${_release}/bazel-diff-rust-linux-amd64")
source_aarch64=("bazel-diff-rust-${pkgver}-aarch64::${_release}/bazel-diff-rust-linux-arm64")
sha256sums=('74ea95dab7744942b7fdbb94e296bc1c391862a62081c092d965cd873c0457ed')
sha256sums_x86_64=('9c99f09a83d5afcfeac816e0c0ff5d4ddaee207a878ee9a0916d2a113a0a850a')
sha256sums_aarch64=('25b3fa410aedb1560c8d82167248759ee6d3db92b138cc858f8fc308b75d46d6')

package() {
  install -Dm755 bazel-diff-rust-"${pkgver}"-"${CARCH}" "${pkgdir}/usr/bin/bazel-diff"
  install -Dm644 "bazel-diff-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

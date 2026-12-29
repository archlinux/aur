# Maintainer: agony <27015 at riseup dot net>

pkgname=bazel-diff-bin
pkgver=88.0.0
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
sha256sums_x86_64=('675284c5b0ce0c1a079d0ed2aaf7f551adafbd8231f803b7634bd55321aa2a9d')
sha256sums_aarch64=('c2a2aa638512b4ebe73f4d74760c71e531e325a74005e654832d0ba3e8ffb40b')

package() {
  install -Dm755 bazel-diff-rust-"${pkgver}"-"${CARCH}" "${pkgdir}/usr/bin/bazel-diff"
  install -Dm644 "bazel-diff-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

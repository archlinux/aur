# Maintainer: agony <27015 at riseup dot net>

pkgname=bazel-diff-bin
pkgver=85.0.0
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
sha256sums_x86_64=('f2179c92cf1baa5f5db84e92e13a4f8d7693897c4eaf2cb9fccffaf61f404ba9')
sha256sums_aarch64=('e86fbcf3eaed98f367a62f8c54873400506587a96bbd126481ddd833d5d09dcd')

package() {
  install -Dm755 bazel-diff-rust-"${pkgver}"-"${CARCH}" "${pkgdir}/usr/bin/bazel-diff"
  install -Dm644 "bazel-diff-${pkgver}-LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

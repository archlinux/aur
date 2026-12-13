# Maintainer: Samet Güzeldemirci <samet@guzeldemirci.com>
pkgname=higgsfield-cli-bin
pkgver=1.2.3
pkgrel=3
pkgdesc="Command-line client for Higgsfield AI image, video, 3D and audio generation models (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/higgsfield-ai/cli"
license=('MIT')
provides=('higgsfield-cli')
conflicts=('higgsfield-cli')
source_x86_64=("https://github.com/higgsfield-ai/cli/releases/download/v${pkgver}/hf_${pkgver}_linux_amd64.tar.gz"
               "https://raw.githubusercontent.com/higgsfield-ai/cli/v${pkgver}/LICENSE")
source_aarch64=("https://github.com/higgsfield-ai/cli/releases/download/v${pkgver}/hf_${pkgver}_linux_arm64.tar.gz"
                "https://raw.githubusercontent.com/higgsfield-ai/cli/v${pkgver}/LICENSE")
sha256sums_x86_64=('0ed594ae42646d494b9eaeec4359211f6cfd653ce4f790aa4ca6a48c1a431529'
                    '9da656d6226936542be59478dbf775057dfdeade2629d35e0832108c2b7aecc0')
sha256sums_aarch64=('efa302d6d189b81d98d09884830f6b0f89cab7a8c07117825b758d2cc6b49259'
                     '9da656d6226936542be59478dbf775057dfdeade2629d35e0832108c2b7aecc0')

package() {
  install -Dm755 "$srcdir/hf" "$pkgdir/usr/bin/higgsfield"
  ln -s higgsfield "$pkgdir/usr/bin/higgs"
  ln -s higgsfield "$pkgdir/usr/bin/hf"
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

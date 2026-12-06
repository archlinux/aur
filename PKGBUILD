# Maintainer: Runewarp Maintainers <maintainers@runewarp.com>
# Contributor: dtcristo
pkgname=runewarp-bin
pkgver=0.3.0
pkgrel=1
pkgdesc='Ingress tunneling platform for exposing local services over outbound QUIC'
arch=('x86_64' 'aarch64')
url='https://runewarp.com'
license=('Apache-2.0')
depends=('glibc' 'gcc-libs')
provides=('runewarp')
conflicts=('runewarp' 'runewarp-git')
source_x86_64=("https://github.com/runewarp/runewarp/releases/download/v0.3.0/runewarp-0.3.0-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("https://github.com/runewarp/runewarp/releases/download/v0.3.0/runewarp-0.3.0-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('f47de9d9cc42472e9113a49ce893df45b30f60a67a63fff5fbdfcf1b25e5abbb')
sha256sums_aarch64=('21fb399db62bb0697ac728e558ac527d33bf02d5f9b13854c242c5af883c131e')

package() {
  cd "${srcdir}/runewarp-0.3.0-${CARCH}-unknown-linux-gnu"
  install -Dm755 runewarp "${pkgdir}/usr/bin/runewarp"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/runewarp/README.md"
  install -Dm644 CHANGELOG.md "${pkgdir}/usr/share/doc/runewarp/CHANGELOG.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/runewarp/LICENSE"
}

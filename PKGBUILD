# Maintainer: Agustin Carrasco <asermax@gmail.com>

_pkgname=tear
pkgname=tear-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Deterministic simulation and model-based testing toolkit for finding concurrency, state and protocol bugs"
arch=('x86_64' 'aarch64')
url="https://github.com/anomalyco/tear"
license=('MIT')
depends=('glibc' 'libgcc')
optdepends=(
  'bun: run *.tear.ts model tests'
  'nodejs: run property tests and tear exports in Node runners'
  'rust: test Rust crates'
  'ffmpeg: export recordings with tear view --video'
)
provides=('tear')
conflicts=('tear' 'tear-git')
source_x86_64=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/${_pkgname}-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('2f1b9d104b7f88c412cfd1c900f65d94dfa3154814ec979ac7695ab4a194b6d5')
sha256sums_aarch64=('20a3588fab7c0e3e7740ffb08b88a49902ff68df087960b075f24532c9f1f220')

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}-unknown-linux-gnu"

  install -Dm755 tear "${pkgdir}/usr/bin/tear"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

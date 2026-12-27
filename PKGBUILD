# Maintainer: John-Michael Mulesa <jmulesa@gmail.com>
pkgname=carryout-bin
pkgver=0.3.2
pkgrel=1
pkgdesc="Resumable, verifying downloader for multi-part Google Takeout exports (Pre-compiled Binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/jm2/carryout"
license=('GPL-3.0-or-later')
provides=("carryout=${pkgver}")
conflicts=('carryout')
# The release binaries are static and already stripped: nothing to strip and
# no debug info to split out.
options=('!strip' '!debug')
# The release's Linux archives (binary, README, LICENSE); the sums match the
# release's SHA256SUMS.txt and GitHub's published asset digests.
source_x86_64=("${url}/releases/download/v${pkgver}/carryout_${pkgver}_linux_amd64.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/carryout_${pkgver}_linux_arm64.tar.gz")
sha256sums_x86_64=('e642cc75b560e19c2735c1a264387886be283e2b1bdf750f5de8c1383043f0d8')
sha256sums_aarch64=('f7061fed059a90fa1ec451b10950f3bdb8b8ac0c0f0d5dda6eaa72011311cde4')

package() {
  install -Dm755 carryout "${pkgdir}/usr/bin/carryout"
  # GPL-3.0 is in Arch's licenses package; README goes with the docs.
  install -Dm644 README.md "${pkgdir}/usr/share/doc/carryout/README.md"
}

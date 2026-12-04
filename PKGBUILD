# Maintainer: nabbisen
#
# Filled from this repository by `packaging/aur/render.sh` -- see `../stikk/PKGBUILD.in` for why
# no number here is written by hand.
#
# **The release's own static musl archives**, for the two architectures stikk publishes.
pkgname=stikk-bin
pkgver=0.23.0
pkgrel=1
pkgdesc='A terminal UI for the prikk version control system (prebuilt, statically linked)'
arch=('x86_64' 'aarch64')
url='https://github.com/prikk-vcs/stikk'
license=('Apache-2.0')
# See `../stikk/PKGBUILD.in` on the versioned prikk dependency. Nothing links here -- the archive
# is statically linked -- so there is no library dependency to declare.
depends=('prikk>=0.28')
provides=("stikk=$pkgver")
conflicts=('stikk')
# **`!strip` is the point** (RFC 051 F2): stripping would rewrite the binary, and then
# `gh attestation verify` on the release archive would no longer speak for what pacman installed.
# Measured: with these options the installed `/usr/bin/stikk` is byte-identical to the archive's.
options=('!strip' '!debug')
source_x86_64=("https://github.com/prikk-vcs/stikk/releases/download/$pkgver/stikk-$pkgver-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("https://github.com/prikk-vcs/stikk/releases/download/$pkgver/stikk-$pkgver-aarch64-unknown-linux-musl.tar.gz")
# From the release's own `.sha256` assets for this version.
sha256sums_x86_64=('67b5fa22219afa909c46bc4f3b3537a077e7c07c9cd04711013a83e583bbe4ca')
sha256sums_aarch64=('0ff8aafd9485ff15ba70e88be0680bdc744fe37cf4ed4e2e9cb55589f0cbf7cb')

package() {
  cd "stikk-$pkgver-$CARCH-unknown-linux-musl"
  install -Dm755 stikk "$pkgdir/usr/bin/stikk"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 CHANGELOG.md "$pkgdir/usr/share/doc/$pkgname/CHANGELOG.md"
}

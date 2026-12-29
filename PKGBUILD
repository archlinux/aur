# Maintainer: Ryan Putrama Yahya <punkofthedeath at gmail.com>
pkgname=ngit
pkgver=3.3.1
pkgrel=2
pkgdesc='cli and git plugin for code collaboration over nostr'
arch=('any')
url='https://ngit.dev/'
license=('MIT')
makedepends=('cargo')
depends=('git' 'libsecp256k1')
source=("git+https://ngit.danconwaydev.com/npub15qydau2hjma6ngxkl2cyar74wzyjshvl65za5k5rl69264ar2exs5cyejr/ngit.git#tag=v${pkgver}")
sha256sums=('180af63c538a98e4f53f179e85eea9d5f94966b7d861998deba7a9d3a7044302')

build() {
  cd "${pkgname}"
  cargo build --release
}

package() {
  cd "${pkgname}"
  install -Dm 0755 "target/release/ngit" "${pkgdir}/usr/bin/ngit"
  install -Dm 0755 "target/release/git-remote-nostr" "${pkgdir}/usr/bin/git-remote-nostr"
}

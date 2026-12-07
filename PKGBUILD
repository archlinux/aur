# Maintainer: Ryan Putrama Yahya <punkofthedeath at gmail.com>
pkgname=ngit
pkgver=3.3.0
pkgrel=2
pkgdesc='cli and git plugin for code collaboration over nostr'
arch=('any')
url='https://ngit.dev/'
license=('MIT')
makedepends=('cargo')
depends=('git' 'libsecp256k1')
source=("git+https://ngit.danconwaydev.com/npub15qydau2hjma6ngxkl2cyar74wzyjshvl65za5k5rl69264ar2exs5cyejr/ngit.git#tag=v${pkgver}")
sha256sums=('732b9d583ddb50240403f3d2a839f93399686459bf1e1330e609450f8aba70e9')

build() {
  cd "${pkgname}"
  cargo build --release
}

package() {
  cd "${pkgname}"
  install -Dm 0755 "target/release/ngit" "${pkgdir}/usr/bin/ngit"
  install -Dm 0755 "target/release/git-remote-nostr" "${pkgdir}/usr/bin/git-remote-nostr"
}

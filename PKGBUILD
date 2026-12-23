pkgname=jetdb-cli-git
pkgver=0.4.0.r2.g56f3317
pkgrel=1
pkgdesc="Command-line tool for reading Microsoft Access databases (.mdb/.accdb) (git version)"
arch=('x86_64')
url="https://github.com/dominion525/jetdb"
license=('MIT' 'Apache-2.0')
depends=('gcc-libs' 'glibc')
makedepends=('git' 'cargo')
provides=("jetdb-cli=${pkgver}")
conflicts=('jetdb-cli' 'jetdb-cli-bin')
source=("git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd jetdb
  git describe --long --tags --abbrev=7 | sed -E 's/^v//;s/-([0-9]+)-g/.r\1.g/'
}

prepare() {
  cd jetdb
  cargo fetch --locked
}

build() {
  cd jetdb
  cargo build --release --locked --offline -p jetdb-cli
}

check() {
  cd jetdb
  cargo test --release --locked --offline -p jetdb-cli
}

package() {
  cd jetdb
  install -Dm755 target/release/jetdb "${pkgdir}/usr/bin/jetdb"
  install -Dm644 LICENSE-MIT "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
}

pkgname=jetdb-cli-bin
pkgver=0.4.0
pkgrel=1
pkgdesc="Command-line tool for reading Microsoft Access databases (.mdb/.accdb) (binary release)"
arch=('x86_64')
url="https://github.com/dominion525/jetdb"
license=('MIT' 'Apache-2.0')
depends=('gcc-libs' 'glibc')
provides=("jetdb-cli=${pkgver}")
conflicts=('jetdb-cli' 'jetdb-cli-git')
source=("${url}/releases/download/v${pkgver}/jetdb-x86_64-unknown-linux-gnu.tar.gz")
sha256sums=('f3368296620a2ce7775de8a34920b46b42bd5385e546aa60fccd2fec69b5a911')

package() {
  install -Dm755 jetdb "${pkgdir}/usr/bin/jetdb"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

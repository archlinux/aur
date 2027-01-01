# Maintainer: Minh Ha <minhha7036@gmail.com>
pkgname=carinasql-bin
pkgver=0.3.0
pkgrel=1
pkgdesc="Terminal SQL database client for SQLite, PostgreSQL, and MySQL"
arch=('x86_64')
url="https://github.com/navia-lab/carinasql"
license=('GPL-3.0-or-later')
depends=('glibc')
optdepends=('libsecret: OS keyring credential storage')
provides=('carinasql')
conflicts=('carinasql')
options=('!strip' '!debug')
source=("carinasql-${pkgver}-linux-x86_64.tar.gz::https://github.com/navia-lab/carinasql/releases/download/v${pkgver}/carinasql-${pkgver}-linux-x86_64.tar.gz")
sha256sums=('29925cb28979e51208496bcacb952d1f49b03065a80cc4e86b5944e7c7a71931')

package() {
    install -Dm755 "${srcdir}/carinasql" "${pkgdir}/usr/bin/carinasql"
    ln -s carinasql "${pkgdir}/usr/bin/csql"
    install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 "${srcdir}/THIRD_PARTY_LICENSES.txt" "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_LICENSES.txt"
}

# Maintainer: agony <27015 at riseup dot net>

pkgname=levelrail-cli-bin
pkgver=2.0.0
pkgrel=1
pkgdesc='Command line client for Levelrail, a self-hosted deployment platform (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/glincker/levelrail'
license=('Apache-2.0')
optdepends=('git: check that a commit is pushed and add git remotes'
            'mariadb-clients: open MySQL and MariaDB databases with databases connect --launch'
            'postgresql-libs: open PostgreSQL databases with databases connect --launch'
            'valkey: open Redis and Valkey databases with databases connect --launch'
            'xdg-utils: open previews and the dashboard in a browser')
provides=("levelrail-cli=${pkgver}")
conflicts=('levelrail-cli')
install=levelrail-cli.install
_release="${url}/releases/download/v${pkgver}"
_raw="https://raw.githubusercontent.com/glincker/levelrail/v${pkgver}"
source=("levelrail-${pkgver}-README.md::${_raw}/README.md"
        "levelrail-${pkgver}-NOTICE::${_raw}/NOTICE")
source_x86_64=("levelrail-cli-${pkgver}-linux-amd64.deb::${_release}/levelrail-cli-linux-amd64.deb")
source_aarch64=("levelrail-cli-${pkgver}-linux-arm64.deb::${_release}/levelrail-cli-linux-arm64.deb")
sha256sums=('db50e7a9504733455e0f6b8fee22d2801d3e49e5a3002b72a82af1e71658ffd9'
            '76b708263f17bc2b2e2d51cd4da650187ae855577e1ea3c012de34f7746c9071')
sha256sums_x86_64=('b5eb9a387e0287ec16e3a960daf67d30036255d480d8f23abf814fc2b7cb65ec')
sha256sums_aarch64=('875cf9c1b33a79d5c29eb683d68205b448f649604d84b11a3fb84c4f895a6fd3')

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
  rm -r "${pkgdir}/usr/share/doc/levelrail-cli"
  install -Dm644 "levelrail-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "levelrail-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}

# Maintainer: agony <27015 at riseup dot net>

pkgname=levelrail-cli-bin
pkgver=2.2.0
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
sha256sums=('1260c1aebdc6680dfe98f69ba293a154461f685514da9591b7acfd108183834d'
            'aae7bf5c20d2000ec2809a1703aeb4eb2835c50291926add7c2ddf55b322742c')
sha256sums_x86_64=('dd90869b5e334e73a8dcb29d8f8da29a67bbac64bb2c3e44607f4259998bcedb')
sha256sums_aarch64=('76822c157da45c32ed78700120ffd142f51b4c3828b8698f7cfddb8c9b43cdc7')

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
  rm -r "${pkgdir}/usr/share/doc/levelrail-cli"
  install -Dm644 "levelrail-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "levelrail-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}

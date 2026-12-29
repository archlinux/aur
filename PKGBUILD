# Maintainer: agony <27015 at riseup dot net>

pkgname=levelrail-cli-bin
pkgver=2.1.4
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
sha256sums=('9f98383c083e648e5712a31af115b4064ee4a1204dbb4a38a40924f7d77c5abd'
            'aae7bf5c20d2000ec2809a1703aeb4eb2835c50291926add7c2ddf55b322742c')
sha256sums_x86_64=('67bed2a2376bacd1c179c8227e3885aeecdae11121f7f2304f5c8c336c27bfc4')
sha256sums_aarch64=('e5f41b034165a9bc70a268681c53c35bf21aa31b28bfd832d6b571b47d51554e')

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
  rm -r "${pkgdir}/usr/share/doc/levelrail-cli"
  install -Dm644 "levelrail-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "levelrail-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}

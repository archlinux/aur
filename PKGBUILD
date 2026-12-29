# Maintainer: agony <27015 at riseup dot net>

pkgname=levelrail-cli-bin
pkgver=2.1.5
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
sha256sums=('c4ce9f600a33d4821037db5c7fa3bf1c04ad5d318e1e648e30e8715fc4614ece'
            'aae7bf5c20d2000ec2809a1703aeb4eb2835c50291926add7c2ddf55b322742c')
sha256sums_x86_64=('399fe03cfeae3d08db8aae0fa8f8f05bba8cf25cd63847b8bf0340d0b3657f45')
sha256sums_aarch64=('d19b4fed30a135f39fdb99dd38e848be9c250eaaf606a7b3ed11f1dca3e07635')

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
  rm -r "${pkgdir}/usr/share/doc/levelrail-cli"
  install -Dm644 "levelrail-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "levelrail-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}

# Maintainer: agony <27015 at riseup dot net>

pkgname=levelrail-cli-bin
pkgver=1.8.2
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
sha256sums=('bf7f27a2a1781ef64c2d035ecee78be06d5f3a8764a553fccdce664a25fc2767'
            '76b708263f17bc2b2e2d51cd4da650187ae855577e1ea3c012de34f7746c9071')
sha256sums_x86_64=('badb827753271cf85bcf6df8b0fc219437150824cdc831174df05495e7f08a80')
sha256sums_aarch64=('583359b3bef15e219371e1e1df3c1faa7f095e366454fefde1ec94d47ac2b50c')

package() {
  bsdtar -xf data.tar.gz -C "${pkgdir}"
  rm -r "${pkgdir}/usr/share/doc/levelrail-cli"
  install -Dm644 "levelrail-${pkgver}-README.md" "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 "levelrail-${pkgver}-NOTICE" "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}

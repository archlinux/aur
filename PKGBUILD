# Maintainer: agony <27015 at riseup dot net>

pkgname=pgstream-bin
pkgver=1.7.0
pkgrel=1
pkgdesc='PostgreSQL replication with DDL changes (prebuilt)'
arch=('x86_64' 'aarch64')
url='https://github.com/xataio/pgstream'
license=('Apache-2.0')
depends=('postgresql-libs')
provides=("pgstream=${pkgver}")
conflicts=('pgstream')
_release="${url}/releases/download/v${pkgver}"
source_x86_64=("pgstream-${pkgver}.linux.amd64::${_release}/pgstream.linux.amd64")
source_aarch64=("pgstream-${pkgver}.linux.arm64::${_release}/pgstream.linux.arm64")
sha256sums_x86_64=('f861de8223a5e42ccaa7205ef936c8e02d62a3e27384b4ae114a6578f74adcd8')
sha256sums_aarch64=('049f2bf24b83c61c638212e76578f0b8c7a694c071fe67275d001df2a1ad7943')

build() {
  install -m755 "pgstream-${pkgver}".linux.* pgstream
  for shell in bash fish zsh; do
    ./pgstream completion "${shell}" > "completion.${shell}"
  done
}

package() {
  install -Dm755 pgstream -t "${pkgdir}/usr/bin"
  install -Dm644 completion.bash "${pkgdir}/usr/share/bash-completion/completions/pgstream"
  install -Dm644 completion.fish "${pkgdir}/usr/share/fish/vendor_completions.d/pgstream.fish"
  install -Dm644 completion.zsh "${pkgdir}/usr/share/zsh/site-functions/_pgstream"
}

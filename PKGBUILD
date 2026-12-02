# Maintainer: robertfoster
pkgname=reposync-zextras
pkgver=0.14.1 # renovate: datasource=github-tags depName=Zextras/reposync
pkgrel=1
pkgdesc="Mirrors Debian and RedHat repositories to an AWS S3 bucket (with Cloudfront support) or a local directory"
arch=('x86_64')
url="https://github.com/Zextras/reposync"
license=('AGPL-3.0-or-later')
depends=()
makedepends=('cargo')
source=(
  "${url}/archive/refs/tags/${pkgver}.tar.gz"
)

build() {
  cd "reposync-${pkgver}"

  cargo build --release
}

package() {
  cd "reposync-${pkgver}"
  install -Dm755 "target/release/reposync" \
    "${pkgdir}/usr/bin/reposync"
}

sha256sums=('4caab8cf4e44ddc9e28ddabb4aa93f64eb29c0756df8c5ae660eeeec09da9d02')

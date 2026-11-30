# Maintainer: robertfoster
pkgname=reposync-zextras
pkgver=0.14.0 # renovate: datasource=github-tags depName=Zextras/reposync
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

sha256sums=('bb14e7a023eae18413e4001dae9a22d972a456bab9e4b43a0e8c0f3325449542')

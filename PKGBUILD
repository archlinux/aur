# Maintainer: Braulio Oliveira <brauliobo@gmail.com>
# Release package: builds the tag v$pkgver from GitHub.
pkgname=pg_sift
pkgver=6.0.0rc7
pkgrel=1
pkgdesc='Columnar analytics, column tables, and BM25 full-text search for PostgreSQL'
arch=('x86_64' 'aarch64')
url='https://github.com/brauliobo/pg_sift'
license=('PostgreSQL')
depends=('postgresql>=17' 'postgresql<20' 'lz4' 'zstd')
optdepends=('curl: tiering to S3 and R2 object storage')
install=pg_sift.install
makedepends=('git' 'make' 'gcc' 'python')
source=("pg_sift::git+$url.git#tag=v$pkgver")
sha256sums=('f8dbd0e58469bea2e9bd88bfe88128bccb3afa3f7a1d490510a7cdf04d00d203')

build() {
  cd pg_sift
  make SIFT_LTO=1
}

package() {
  cd pg_sift
  make SIFT_LTO=1 DESTDIR="$pkgdir" install
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE NOTICE
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md docs/*.md
}

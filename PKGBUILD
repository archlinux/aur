# Maintainer: Braulio Oliveira <brauliobo@gmail.com>
# Release package: builds the tag v$pkgver from GitHub.
pkgname=pg_sift
pkgver=6.0.0rc5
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
sha256sums=('55ec42dd5af74cd3b4498ea92efb7b3aec5e7c25a15ac2c4317bf91e50ecef61')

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

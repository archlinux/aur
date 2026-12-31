# Maintainer: Muhtasham Nawr al-Mahmud <muhtaseem2005@gmail.com>
# This file is .github/aur/metastore-rs-bin/PKGBUILD in the repository of
# metastore-rs. Each release replaces the one on AUR.
pkgname=metastore-rs-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='Save, compare and restore file permissions, owners, ACLs and xattrs, with or without Git'
arch=(x86_64 aarch64)
url='https://github.com/mnalmahmud/metastore-rs'
license=(MIT)
depends=(glibc) # only for its getent, which finds accounts in LDAP and SSSD
optdepends=('git: use the hooks')
provides=("metastore-rs=$pkgver")
conflicts=(metastore-rs metastore) # the second is another program with the same command
options=(!strip !debug)
_download="$url/releases/download/v$pkgver/metastore-rs-linux"
source_x86_64=("metastore-rs-$pkgver-linux-x86_64.tar.gz::$_download-x86_64.tar.gz")
source_aarch64=("metastore-rs-$pkgver-linux-aarch64.tar.gz::$_download-aarch64.tar.gz")
sha256sums_x86_64=('b03b213b2206d20c2bea00d2472f4917806d1e4ded5a915fd2ed6d57973590e8')
sha256sums_aarch64=('0d4298e8541f217b53da9826a65c545db73d05b9189e044520a47666187f4f05')

package() {
  cd "metastore-rs-linux-$CARCH"
  install -Dm755 -t "$pkgdir/usr/bin" metastore
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE THIRD-PARTY-LICENSES.txt
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md
  cp -R docs examples "$pkgdir/usr/share/doc/$pkgname"
}

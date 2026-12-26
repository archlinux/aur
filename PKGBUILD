# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=xfstests
pkgver=2026.12.25
pkgrel=1
pkgdesc="Filesystem regression test suite (fstests)"
arch=('x86_64' 'aarch64')
url="https://git.kernel.org/pub/scm/fs/xfs/xfstests-dev.git"
license=('GPL-2.0-only')
depends=('bash' 'acl' 'attr' 'bc' 'e2fsprogs' 'fio' 'gawk' 'gdbm' 'libaio' 'libcap' 'liburing' 'lvm2'
         'psmisc' 'python' 'quota-tools' 'sqlite' 'util-linux' 'xfsprogs')
makedepends=('git' 'autoconf' 'automake' 'libtool' 'linux-api-headers')
optdepends=('btrfs-progs: test btrfs'
            'f2fs-tools: test f2fs'
            'exfatprogs: test exfat'
            'xfsdump: xfsdump tests'
            'dump: ext dump tests')
source=("git+https://git.kernel.org/pub/scm/fs/xfs/xfstests-dev.git#tag=v$pkgver")
sha256sums=('f589442a285c056e875d2c3ca53dcd3f9322aa1a8e9730a17ec3c513e6f4f824')

build() {
  cd xfstests-dev
  make
}

package() {
  cd xfstests-dev
  DIST_ROOT=/ make DESTDIR="$pkgdir" PKG_USER=root PKG_GROUP=root install
}

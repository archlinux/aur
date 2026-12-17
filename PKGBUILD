# Maintainer: Ben Copeland <ben@copeland.me.uk>
pkgname=xfstests
pkgver=2026.12.07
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
sha256sums=('SKIP')

build() {
  cd xfstests-dev
  make
}

package() {
  cd xfstests-dev
  DIST_ROOT=/ make DESTDIR="$pkgdir" PKG_USER=root PKG_GROUP=root install
}

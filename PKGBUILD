# Maintainer: callmetango
# Contributor: Antonio Rojas <arojas@archlinux.org>

pkgname=sonic-partition-manager-core
pkgver=26.12.0
pkgrel=1
pkgdesc='Library for managing partitions in SonicDE'
arch=('x86_64')
url='https://github.com/Sonic-DE/sonic-partition-manager-core'
license=('GPL-3.0-or-later')
depends=(
	'glibc'
	'libgcc'
	'libstdc++'
	'qt6-base'
	'smartmontools'
	'sonic-frameworks-core-addons'
	'sonic-frameworks-internationalization'
	'sonic-frameworks-widgets-addons'
	'sonic-polkit'
	'udev'
	'util-linux'
	'util-linux-libs'
)
makedepends=(
	'sonic-frameworks-cmake-modules'
)
optdepends=(
	'bcachefs-tools: Bcachefs support'
	'btrfs-progs: Btrfs support'
	'cryptsetup: LUKS support'
	'dosfstools: FAT support'
	'e2fsprogs: ext2/3/4 support'
	'exfat-utils: exFAT support'
	'exfatprogs: exFAT support (alternative to exfat-utils)'
	'f2fs-tools: F2FS support'
	'fatresize: FAT resize support'
	'jfsutils: JFS support'
	'lvm2: LVM support'
	'mdadm: software RAID support'
	'nilfs-utils: NILFS2 support'
	'ntfsprogs: NTFS support'
	'udftools: UDF support'
	'xfsprogs: XFS support'
)
provides=('kpmcore')
conflicts=('kpmcore')
groups=(
	'sonicde-applications'
	'sonicde-system'
)
source=("$pkgname-$pkgver.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('d2f9d0866104baf5e4f4d3665008e71fe55801fddfe948b3f2112115ed4bc96f')

build() {
	cmake -B build -S "$pkgname-$pkgver" \
		-DBUILD_TESTING=OFF
	cmake --build build
}

package() {
	DESTDIR="$pkgdir" cmake --install build
}

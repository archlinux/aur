# Maintainer: Fermín Olaiz <fermin@olaiz.net>
# Contributor: gardar <aur@gardar.net>

_pkgname=zfsbootmenu
pkgname="$_pkgname-git"
pkgver=3.1.0.r24.g4293dd1
pkgrel=1
pkgdesc="ZFS bootloader for root-on-ZFS systems"
license=('MIT')
url="https://github.com/zbm-dev/$_pkgname"
arch=('any')
depends=('zfs' 'kexec-tools' 'fzf' 'bash' 'mbuffer' 'ncurses' 'perl-sort-versions' 'perl-boolean' 'perl-yaml-pp' 'openssl')
makedepends=('git')
optdepends=(
	'dracut: build the image with dracut'
	'mkinitcpio: build the image with mkinitcpio'
	'binutils: build a UEFI executable (objcopy, objdump)'
	'systemd: UEFI stub for building a UEFI executable'
	'efibootmgr: create EFI boot entries for the image'
	'refind: boot the image'
	'syslinux: boot the separate kernel/initramfs (see contrib/syslinux-update.sh)'
	'grub: boot the separate kernel/initramfs'
)
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
source=("$_pkgname::git+$url.git#branch=master" "99-zfsbootmenu.hook")
sha512sums=('SKIP' '7f590461bf07c4dee551aaf280f48ebc40ab6fc0478573793777477010565dcd76c7eea6ff20460d66fce1bb6bedd3bbab068eb45ea311636b39227a81ab481f')
backup=("etc/$_pkgname/config.yaml" "etc/$_pkgname/mkinitcpio.conf" "etc/$_pkgname/dracut.conf.d/omit-drivers.conf" "etc/$_pkgname/dracut.conf.d/$_pkgname.conf")

pkgver() {
	cd "$_pkgname"
	git describe --long --tags --abbrev=7 --match 'v[0-9]*' | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

package() {
	cd "$_pkgname"
	make install DESTDIR="$pkgdir"
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 "$srcdir/99-zfsbootmenu.hook" "$pkgdir/usr/share/doc/$pkgname/hooks/99-zfsbootmenu.hook"
}

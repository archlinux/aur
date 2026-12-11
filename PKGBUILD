# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqportal:
# the same files and dependencies, without compiling anything.

pkgname=uqportal-bin
pkgver=0.20.2
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqportal'
pkgdesc='uQ'\''s file manager, file picker and Open with dialog (an xdg-desktop-portal backend) in the uQ theme (prebuilt)'
license=('GPL-3.0-or-later')
depends=('xdg-desktop-portal' 'qt6-base>=6.9' 'qt6-declarative>=6.9' 'qt6-svg' 'glibc' 'gcc-libs' 'hicolor-icon-theme' 'xdg-utils' 'libarchive' 'glib2' 'libcups' 'gvfs' 'gvfs-mtp' 'polkit')
optdepends=('qt6-wayland: run natively on Wayland' 'papirus-icon-theme: the icons uQ uses' 'ffmpegthumbnailer: thumbnails of videos' 'bubblewrap: run thumbnailers in a sandbox' 'papers: thumbnails of PDFs (evince works too)' 'udisks2: mount, unlock, eject, format and rename drives from the side list' 'ntfsprogs: format, rename and check Windows (NTFS) drives' 'exfatprogs: format, rename and check exFAT drives' 'dosfstools: format, rename and check FAT32 drives' 'btrfs-progs: format drives as Btrfs' 'gvfs-smb: Windows and NAS shares' 'oysterav: flagged files and the last scan shown in each folder' 'uqexec: Windows programs and Wine prefixes on the right-click menu (0.1.7 or later)' 'gutcheck: a Git submenu on folders (gutcheck-bin 0.32.0 or later)' 'uq: Files page in uQ Settings')
provides=('uqportal=0.20.2')
conflicts=('uqportal' 'uq<0.3.41')
install='uqportal-bin.install'
options=('!strip' '!debug')
source=('uqportal-0.20.2-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqportal/releases/download/v0.20.2/uqportal-0.20.2-1-x86_64.pkg.tar.zst')
noextract=('uqportal-0.20.2-1-x86_64.pkg.tar.zst')
sha256sums=('9f2b49384fac4a1aee09d54941992ac3da2066206638c0a1a8dfe14d40fd7d8c')

package() {
    bsdtar -xpf "$srcdir/uqportal-0.20.2-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uqportal" ] || mv "$pkgdir/usr/share/licenses/uqportal" "$pkgdir/usr/share/licenses/uqportal-bin"
}

# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of uqportal:
# the same files and dependencies, without compiling anything.

pkgname=uqportal-bin
pkgver=0.9.0
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/uqportal'
pkgdesc='uQ'\''s file manager, file picker and Open with dialog (an xdg-desktop-portal backend) in the uQ theme (prebuilt)'
license=('GPL-3.0-or-later')
depends=('xdg-desktop-portal' 'qt6-base>=6.9' 'qt6-declarative>=6.9' 'qt6-svg' 'glibc' 'gcc-libs' 'hicolor-icon-theme' 'xdg-utils' 'libarchive' 'glib2' 'gvfs' 'gvfs-mtp' 'polkit')
optdepends=('qt6-wayland: run natively on Wayland' 'papirus-icon-theme: the icons uQ uses' 'ffmpegthumbnailer: thumbnails of videos' 'udisks2: mount, unlock and eject drives from the side list' 'gvfs-smb: Windows and NAS shares' 'oysterav: flagged files and the last scan shown in each folder' 'uq: File picker page in uQ Settings')
provides=('uqportal=0.9.0')
conflicts=('uqportal' 'uq<0.3.41')
install='uqportal-bin.install'
options=('!strip' '!debug')
source=('uqportal-0.9.0-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/uqportal/releases/download/v0.9.0/uqportal-0.9.0-1-x86_64.pkg.tar.zst')
noextract=('uqportal-0.9.0-1-x86_64.pkg.tar.zst')
sha256sums=('6a4f44ef8d7163029b6e571b590e0a5ef1a1f680a6cd74d359fc75ca45b52e5a')

package() {
    bsdtar -xpf "$srcdir/uqportal-0.9.0-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/uqportal" ] || mv "$pkgdir/usr/share/licenses/uqportal" "$pkgdir/usr/share/licenses/uqportal-bin"
}

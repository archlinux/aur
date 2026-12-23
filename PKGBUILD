# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of bindle:
# the same files and dependencies, without compiling anything.

pkgname=bindle-bin
pkgver=0.1.119
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/bindle'
pkgdesc='Fresh-install setup wizard and system updater (bindleUP) for Arch Linux (prebuilt)'
license=('GPL-3.0-or-later')
depends=('libgcc' 'libstdc++' 'glibc' 'pacman' 'polkit' 'curl' 'gnupg' 'systemd' 'qt6-base' 'qt6-declarative' 'kirigami' 'hicolor-icon-theme')
optdepends=('snapper: a snapshot before each apply or update, and undo' 'libnotify: the daily update-check notification' 'uq: Bindle'\''s page in uQ Settings (setup, updates, history)')
provides=('bindle=0.1.119')
conflicts=('bindle' 'uq<0.3.41')
options=('!strip' '!debug')
source=('bindle-0.1.119-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/bindle/releases/download/v0.1.119/bindle-0.1.119-1-x86_64.pkg.tar.zst')
noextract=('bindle-0.1.119-1-x86_64.pkg.tar.zst')
sha256sums=('1ff17a6f7f53ca5c2cc5c9b575078cb49c8512a8b4107611697591d9c37dd7b3')

package() {
    bsdtar -xpf "$srcdir/bindle-0.1.119-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/bindle" ] || mv "$pkgdir/usr/share/licenses/bindle" "$pkgdir/usr/share/licenses/bindle-bin"
}

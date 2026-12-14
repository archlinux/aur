# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of hauler:
# the same files and dependencies, without compiling anything.

pkgname=hauler-bin
pkgver=0.8.1
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/hauler'
pkgdesc='Fast, resumable download manager: segmented engine, systemd daemon and Kirigami app (prebuilt)'
license=('GPL-3.0-or-later' 'MIT OR Apache-2.0')
depends=('libgcc' 'openssl' 'libstdc++' 'glibc' 'qt6-base' 'qt6-declarative' 'kirigami' 'kitemmodels' 'qqc2-desktop-style')
optdepends=('uq: Downloads widget in the bar, "Download with hauler" in look=see>do_ and the Downloads page in Settings' 'libsecret: remember site logins in the keyring (secret-tool)' 'polkit: add the browser extension when "From the browser" is switched on')
provides=('hauler=0.8.1')
conflicts=('hauler' 'oysterav<0.5.0' 'uq<0.3.41')
install='hauler-bin.install'
options=('!strip' '!debug')
source=('hauler-0.8.1-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/hauler/releases/download/v0.8.1/hauler-0.8.1-1-x86_64.pkg.tar.zst')
noextract=('hauler-0.8.1-1-x86_64.pkg.tar.zst')
sha256sums=('79c6cc323358ef122040cd51b73bb516b0cdabcfd8b69e2bb00cf2905bc663aa')

package() {
    bsdtar -xpf "$srcdir/hauler-0.8.1-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/hauler" ] || mv "$pkgdir/usr/share/licenses/hauler" "$pkgdir/usr/share/licenses/hauler-bin"
}

# Maintainer: asafelobotomy <213836723+asafelobotomy@users.noreply.github.com>
# Written by uQ's packaging/aur-bin/mkbin.sh from the release's own build of bindaru:
# the same files and dependencies, without compiling anything.

pkgname=bindaru-bin
pkgver=0.1.27
pkgrel=1
arch=('x86_64')
url='https://github.com/asafelobotomy/bindaru'
pkgdesc='pacman and AUR package store for uQ, with a visible AUR review gate (prebuilt)'
license=('GPL-3.0-or-later')
depends=('pacman' 'polkit' 'git' 'base-devel' 'curl' 'libarchive' 'qt6-declarative' 'kirigami')
optdepends=('uq: the Software page in uQ Settings' 'distrobox: run .deb and .rpm apps that have no Arch version in a container' 'podman: the container engine distrobox uses' 'rpm-tools: read .rpm files' 'flatpak: install Flathub equivalents of .deb and .rpm apps')
provides=('bindaru=0.1.27')
conflicts=('bindaru' 'bindle<0.1.47' 'oysterav<0.5.0' 'uq<0.3.41')
options=('!strip' '!debug')
source=('bindaru-0.1.27-1-x86_64.pkg.tar.zst::https://github.com/asafelobotomy/bindaru/releases/download/v0.1.27/bindaru-0.1.27-1-x86_64.pkg.tar.zst')
noextract=('bindaru-0.1.27-1-x86_64.pkg.tar.zst')
sha256sums=('2fe90c3b9d9cd68c7eedc83c48aa246a8bb4c50105f18d12466e6f99b0938771')

package() {
    bsdtar -xpf "$srcdir/bindaru-0.1.27-1-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude .PKGINFO --exclude .BUILDINFO \
        --exclude .MTREE --exclude .INSTALL --exclude .CHANGELOG
    [ ! -d "$pkgdir/usr/share/licenses/bindaru" ] || mv "$pkgdir/usr/share/licenses/bindaru" "$pkgdir/usr/share/licenses/bindaru-bin"
}

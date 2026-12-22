# Maintainer: Nguyen Phi <nguyenphidt at gmail dot com>
#
# Kept in https://github.com/ngosen/ibus-ngosen/tree/main/packaging/aur; its release workflow fills in
# sha256sums and pushes it here. Send changes there.

pkgname=ibus-ngosen-bin
pkgver=1.11.0
pkgrel=1
pkgdesc="Ngó Sen, a Vietnamese input method for IBus (prebuilt)"
arch=('x86_64')
url="https://github.com/ngosen/ibus-ngosen"
license=('GPL-3.0-or-later' 'LGPL-2.1-or-later' 'MIT' 'GPL-2.0-or-later' 'CC-BY-SA-4.0' 'ODC-By-1.0' 'CC0-1.0')
depends=('ibus' 'python' 'python-gobject' 'gtk4' 'libadwaita' 'hicolor-icon-theme'
         'glibc' 'gcc-libs' 'libxcb' 'wayland')
provides=("ibus-ngosen=$pkgver-$pkgrel")
# fcitx5-ngosen installs the forward-keys extension of the same name.
conflicts=('ibus-ngosen' 'fcitx5-ngosen')
options=('!debug' '!strip')
# The package its release attaches, built and tested by CI from packaging/arch.
source=("$url/releases/download/ibus-ngosen-$pkgver-$pkgrel/ibus-ngosen-$pkgver-$pkgrel-x86_64.pkg.tar.zst")
# Unpacked in package(), so nothing from an earlier version in $srcdir gets in.
noextract=("ibus-ngosen-$pkgver-$pkgrel-x86_64.pkg.tar.zst")
sha256sums=('5e7bc7aba93859195a94938f15ec3b04622d8ab7853d7d09fbfbf0da7f664488')

package() {
    bsdtar -xf "${noextract[0]}" -C "$pkgdir" --exclude .BUILDINFO --exclude .INSTALL --exclude .MTREE --exclude .PKGINFO
    mv "$pkgdir/usr/share/licenses/ibus-ngosen" "$pkgdir/usr/share/licenses/$pkgname"
}

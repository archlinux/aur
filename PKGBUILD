# Maintainer: Nguyen Phi <nguyenphidt at gmail dot com>
#
# Kept in https://github.com/ngosen/ngosen/tree/main/packaging/aur; its release workflow fills in
# sha256sums and pushes it here. Send changes there.

pkgname=fcitx5-ngosen-bin
# Ngó Sen numbers its own releases from 0.5.0; the epoch keeps them above the 3.5.10 builds.
epoch=1
pkgver=1.21.0
pkgrel=1
pkgdesc="Ngó Sen, a Vietnamese input method for fcitx5 (prebuilt)"
arch=('x86_64')
url="https://github.com/ngosen/ngosen"
license=('GPL-3.0-or-later' 'CC-BY-SA-4.0' 'ODC-By-1.0')
depends=('fcitx5' 'fcitx5-gtk' 'fcitx5-qt' 'hicolor-icon-theme'
         'glibc' 'libstdc++' 'libgcc' 'libxcb' 'python-dbus')
optdepends=('python-qtpy: settings window in Qt'
            'python-pyqt6: settings window in Qt'
            'qt6-svg: settings window in Qt'
            'python-gobject: settings window in GTK, opened on GNOME, Cinnamon and Xfce'
            'libadwaita: settings window in GTK, opened on GNOME, Cinnamon and Xfce'
            'fcitx5-configtool: adding Ngó Sen to the fcitx5 input methods')
provides=("fcitx5-ngosen=$epoch:$pkgver-$pkgrel")
conflicts=('fcitx5-ngosen')
options=('!debug' '!strip')
install=fcitx5-ngosen.install
# The package its release attaches, built and tested by CI from packaging/arch.
source=("$url/releases/download/ngosen-$pkgver-$pkgrel/fcitx5-ngosen-$pkgver-$pkgrel-x86_64.pkg.tar.zst")
# Unpacked in package(), so nothing from an earlier version in $srcdir gets in.
noextract=("fcitx5-ngosen-$pkgver-$pkgrel-x86_64.pkg.tar.zst")
sha256sums=('c30a93606bbb54583c4d26627b83152fd410bf5b786dd1263bd9955f1a8440cb')

package() {
    bsdtar -xf "${noextract[0]}" -C "$pkgdir" --exclude .BUILDINFO --exclude .INSTALL --exclude .MTREE --exclude .PKGINFO
    mv "$pkgdir/usr/share/licenses/fcitx5-ngosen" "$pkgdir/usr/share/licenses/$pkgname"
}

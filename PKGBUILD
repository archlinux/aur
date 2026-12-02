# Maintainer: Jeremy MountainJohnson <jskier@gmail.com>
# Contributor: Virgil Mager <vvmager@gmail.com> (original author)

pkgname=xfce-classiclooks
epoch=1
pkgver=1.0.4
pkgrel=1
pkgdesc="ClassicLooks GTK2/3/4, Qt4/5/6, GNOME Shell 51, and XFCE4 dark panel classic theme"
arch=('any')
url="https://github.com/JSkier21/xfce-classiclooks"
license=('GPL-2.0-only')
depends=('gtk-engine-murrine')
optdepends=(
    'qt5-styleplugins: Qt4/5 theming (set QT_QPA_PLATFORMTHEME=gtk2)'
    'qt6ct: Qt6 theming (set QT_QPA_PLATFORMTHEME=qt6ct)'
    'gnome-shell: GNOME Shell theming (requires User Themes extension)'
    'gnome-shell-extension-user-themes: apply GNOME Shell theme without root'
    'lib32-gtk-engine-murrine: theming for 32-bit GTK2 applications'
    'nemo: recommended file manager'
    'noto-fonts: recommended fonts'
    'elementary-xfce-icons: recommended icon set'
    'python: regenerate the GNOME Shell themes (TOOLS/GNOME-SHELL/gen-gnome-shell.py)'
)
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::https://github.com/JSkier21/xfce-classiclooks/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('de50e0217e07b359293843b5a733ca3cfdb6525dd15076ce1d3ccf1cac1bf65a')

package() {
    cd "$srcdir/xfce-classiclooks-$pkgver"

    # Install all ClassicLooks theme directories to /usr/share/themes
    install -d "$pkgdir/usr/share/themes"
    for dir in ClassicLooks*/; do
        cp -r "${dir%/}" "$pkgdir/usr/share/themes/"
    done

    # Qt6 QSS stylesheet for qt6ct
    install -Dm644 "ClassicLooks/TOOLS/QT/classiclooks-qt6.qss" \
        "$pkgdir/usr/share/qt6ct/qss/classiclooks-qt6.qss"

    # Qt5 font fix for fontconfig (opt-in, see post_install message)
    install -Dm644 "ClassicLooks/TOOLS/SETUP/lib/90-classiclooks_qt5fontfix.conf" \
        "$pkgdir/usr/share/fontconfig/conf.avail/90-classiclooks_qt5fontfix.conf"

    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# Maintainer: Aidan Heeney <aidan.heeney@proton.me>

pkgname=ignition-desktop
pkgver=r81.998d8f9
pkgrel=1
pkgdesc='Native GTK desktop client for the ignition focus timer'
arch=('any')
url='https://github.com/ieatfood314/ignition'
license=('LicenseRef-Unlicensed')
depends=('bash' 'glib2' 'hicolor-icon-theme' 'python' 'python-gobject' 'gtk4' 'webkitgtk-6.0')
_commit=998d8f91b4942df46ac13e0c257f6b6e46c5abb6
source=("$pkgname-$pkgver.tar.gz::https://github.com/ieatfood314/ignition/archive/$_commit.tar.gz"
        'ignition-desktop.sh'
        'ca.heeney.ignition.desktop'
        'UPSTREAM-LICENSE')
sha256sums=('172889f7943ff602971b9919e8f642aea10cf36cfdcbf4be42777ef7a87ea3c8'
            '8098f53767cdd99559c89189370dd702a19bf91d753fea8a5abce9dbe57e2f9e'
            'a7cabe37292082c6849961b3e43d0ad32e1886e52921335ef39a41718cb499d5'
            '1a51b59627d1cee0bef6ff51b429b87d894b380a0dfc039cc5b0b3eb604e136f')

package() {
    cd "ignition-$_commit"
    install -Dm755 desktop/ignition-desktop.py \
        "$pkgdir/usr/lib/ignition-desktop/desktop/ignition-desktop.py"
    install -Dm644 web/icon.svg "$pkgdir/usr/lib/ignition-desktop/web/icon.svg"
    install -Dm644 web/icon.svg \
        "$pkgdir/usr/share/icons/hicolor/scalable/apps/ca.heeney.ignition.svg"
    install -Dm755 "$srcdir/ignition-desktop.sh" "$pkgdir/usr/bin/ignition-desktop"
    install -Dm644 "$srcdir/ca.heeney.ignition.desktop" \
        "$pkgdir/usr/share/applications/ca.heeney.ignition.desktop"
    install -Dm644 "$srcdir/UPSTREAM-LICENSE" \
        "$pkgdir/usr/share/licenses/ignition-desktop/LICENSE"
}

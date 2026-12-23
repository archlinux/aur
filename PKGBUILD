# Maintainer: Eslam Allam <eslamallam73@gmail.com>
pkgname=nextcloud-share-goa
pkgver=1.0.0
pkgrel=1
pkgdesc='Nextcloud Open With sharing via GNOME Online Accounts'
arch=('any')
url="https://aur.archlinux.org/packages/$pkgname"
license=('0BSD')
install="$pkgname.install"
depends=(
    'python'
    'python-gobject'
    'gtk4'
    'libadwaita>=1.7'
    'gnome-online-accounts'
    'gvfs'
    'gvfs-goa'
    'gvfs-dnssd'
    'glib-networking'
    'libnotify'
    'xdg-utils'
)
optdepends=(
    'wl-clipboard: copy links on Wayland'
    'xclip: copy links on X11'
    'gtk4-layer-shell: floating overlay on supported Wayland compositors'
)
conflicts=('luciole-nextcloud-actions')
source=(
    'nextcloud-share-window'
    'nextcloud.py'
    'local.NextcloudShare.desktop'
    'LICENSE'
)
sha256sums=('602db4005ea59e20800c4d72ed12a13e49742cfbb0b31a802cd77e0bcc462b85'
            'fab13befa9726b38c3a26cf12cc2257feb80553fcb5ab84d0375fadcfb6bfe77'
            'a612821846becf0343e97f46d40ccc41438560d9b7d19e3409bf1706674afb72'
            '0db3336be1d50c18d8d0f844a996cdddaf66a018dbdee58ab94933c1c6ffc2e9')

package() {
    install -Dm755 nextcloud-share-window -t "$pkgdir/usr/lib/$pkgname/"
    install -Dm644 nextcloud.py -t "$pkgdir/usr/lib/$pkgname/"
    install -Dm644 local.NextcloudShare.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

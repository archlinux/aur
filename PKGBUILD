# Maintainer: Eslam Allam <eslamallam73@gmail.com>
pkgname=luciole-nextcloud-actions
pkgver=2.0.0
pkgrel=1
pkgdesc='Nextcloud Open With sharing via GNOME Online Accounts'
arch=('any')
url="https://aur.archlinux.org/packages/$pkgname"
license=('0BSD')
install="$pkgname.install"
depends=(
    'luciole'
    'python'
    'python-gobject'
    'gtk4'
    'libadwaita>=1.7'
    'gtk4-layer-shell'
    'gnome-online-accounts'
    'gvfs'
    'gvfs-goa'
    'gvfs-dnssd'
    'glib-networking'
    'wl-clipboard'
    'libnotify'
    'xdg-utils'
)
source=(
    'nextcloud-share-window'
    'nextcloud.py'
    'local.NextcloudShare.desktop'
    'LICENSE'
)
sha256sums=(
    'be34439501fbcda814edea888a5c2dffe45813639c54b1fdd5e1e3b373bfd296'
    'fab13befa9726b38c3a26cf12cc2257feb80553fcb5ab84d0375fadcfb6bfe77'
    '761695a5e6d19833645ce495845d5f2419c70d6e430d7153ef75fad8b3dbb8d7'
    '0db3336be1d50c18d8d0f844a996cdddaf66a018dbdee58ab94933c1c6ffc2e9'
)

package() {
    install -Dm755 nextcloud-share-window -t "$pkgdir/usr/lib/$pkgname/"
    install -Dm644 nextcloud.py -t "$pkgdir/usr/lib/$pkgname/"
    install -Dm644 local.NextcloudShare.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

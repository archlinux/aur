# Maintainer: Eslam Allam <eslamallam73@gmail.com>
pkgname=luciole-nextcloud-actions
pkgver=1.1.0
pkgrel=1
pkgdesc='Nextcloud context menu actions for Luciole via GNOME Online Accounts'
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
optdepends=(
    'zenity: confirmation dialog'
    'kdialog: confirmation dialog'
)
source=(
    'nextcloud-share-window'
    'share.sh'
    'nextcloud-action'
    'luciole-nextcloud-setup'
    'public.sh'
    'expiring.sh'
    'internal.sh'
    'open.sh'
    'unshare.sh'
    'LICENSE'
)
sha256sums=(
    '7ab9fc5cdba57e8ef2a99b5e8c18b9486a5a5e02e8b92840a5d6b33a92046ab7'
    '0dbc8994982a439ec47c34bae58239bd8a9c8241dc49e10fd197f297c8af8df5'
    '67425d16b093b19794287d7081940d9ece95ec7a39208ebc7b526a89111a199e'
    'a90897a5df7f24edececd9ec23e1f26f98ddfe314fd933199cc3bea813faf265'
    'de9a4df1a86a1e754697fdd4232a27eb27405292c0e5d292daf408ad83aa8ef2'
    'fb3aaa72d57b45e5bbcf9a35e0c5ca89bf7222b2077b17f51cef9cc634f8f80a'
    '540a5c5f9c0d15c38c42d3856ec2d3ecdf4b9a23e54434d2d16321bd2405579c'
    '2469e43c49f6d3329f237d3e0f36104c66e37f34e2f9ba418dc5f70985d92585'
    'c2b508e0c828b3829578dca7dd8d2444e8eb7e208630004038f8c990185eec2b'
    '0db3336be1d50c18d8d0f844a996cdddaf66a018dbdee58ab94933c1c6ffc2e9'
)

package() {
    install -Dm755 nextcloud-share-window -t "$pkgdir/usr/lib/$pkgname/"
    install -Dm755 share.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Share..."
    install -Dm755 nextcloud-action -t "$pkgdir/usr/lib/$pkgname/"
    install -Dm755 luciole-nextcloud-setup -t "$pkgdir/usr/bin/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm755 public.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Copy public link"
    install -Dm755 expiring.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Copy 7-day public link"
    install -Dm755 internal.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Copy internal link"
    install -Dm755 open.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Open in browser"
    install -Dm755 unshare.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Remove public links"
}

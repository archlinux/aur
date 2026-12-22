# Maintainer: Eslam Allam <eslamallam73@gmail.com>
pkgname=luciole-nextcloud-actions
pkgver=1.0.0
pkgrel=1
pkgdesc='Nextcloud context menu actions for Luciole via GNOME Online Accounts'
arch=('any')
url="https://aur.archlinux.org/packages/$pkgname"
license=('0BSD')
depends=(
    'luciole'
    'python'
    'python-gobject'
    'gnome-online-accounts'
    'gvfs'
    'gvfs-goa'
    'gvfs-dnssd'
    'glib-networking'
    'wl-clipboard'
    'libnotify'
    'zenity'
    'xdg-utils'
)
source=(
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
    '1bee472536a99842516d35c8638b468e93b7aff7eb989530dd9100039d55bfe8'
    'a90897a5df7f24edececd9ec23e1f26f98ddfe314fd933199cc3bea813faf265'
    'de9a4df1a86a1e754697fdd4232a27eb27405292c0e5d292daf408ad83aa8ef2'
    'fb3aaa72d57b45e5bbcf9a35e0c5ca89bf7222b2077b17f51cef9cc634f8f80a'
    '540a5c5f9c0d15c38c42d3856ec2d3ecdf4b9a23e54434d2d16321bd2405579c'
    '2469e43c49f6d3329f237d3e0f36104c66e37f34e2f9ba418dc5f70985d92585'
    'c2b508e0c828b3829578dca7dd8d2444e8eb7e208630004038f8c990185eec2b'
    '0db3336be1d50c18d8d0f844a996cdddaf66a018dbdee58ab94933c1c6ffc2e9'
)
install="$pkgname.install"

package() {
    install -Dm755 nextcloud-action -t "$pkgdir/usr/lib/$pkgname/"
    install -Dm755 luciole-nextcloud-setup -t "$pkgdir/usr/bin/"
    install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm755 public.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Copy public link"
    install -Dm755 expiring.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Copy 7-day public link"
    install -Dm755 internal.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Copy internal link"
    install -Dm755 open.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Open in browser"
    install -Dm755 unshare.sh "$pkgdir/usr/share/$pkgname/scripts/Nextcloud - Remove public links"
}

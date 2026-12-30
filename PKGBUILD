# Maintainer: goabonga <goabonga@pm.me>
pkgname=iwd-dnsmasq
pkgver=1.1.1
pkgrel=1
pkgdesc='Forward the DHCP DNS and search domain received by iwd to dnsmasq'
arch=('any')
license=('MIT')
depends=('iwd' 'dnsmasq' 'openresolv')
install=$pkgname.install
source=('iwd-dnsmasq-setup' 'iwd-dnsmasq-subscriber' 'LICENSE')
sha256sums=('6cb5f1bccd2ac0d51715c5e15aaad739e732179c137db6528f5e5af3a9ba589a' 'e0d14ae92dd720af05bc5bd38dce0b989ab9e8e8e0a2b8db5df547c6390d6e8c' '502852518896523b75a8670ea80d8f4545bca12a57259175fe0714b271c5c2cc')

package() {
    install -Dm755 iwd-dnsmasq-setup "$pkgdir/usr/bin/iwd-dnsmasq-setup"
    install -dm755 "$pkgdir/etc/dnsmasq.d"
    install -Dm755 iwd-dnsmasq-subscriber "$pkgdir/usr/lib/resolvconf/iwd-dnsmasq"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

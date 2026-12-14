# Maintainer: Dr-Dd <idone.leonardo@gmail.com>
pkgname=usbpoll-dkms
pkgver=0.1.0
pkgrel=1
pkgdesc="Override the polling rate of low/full-speed USB devices on xHCI (DKMS)"
arch=('any')
url="https://aur.archlinux.org/packages/usbpoll-dkms"
license=('GPL-2.0-only')
depends=('dkms')
source=('usbpoll.c' 'Makefile' 'dkms.conf' 'usbpoll-load.conf' 'usbpoll.conf.example' 'README.md')
sha256sums=('3f0ba5679a6d0303a856e1c6f026715d80d76b10d6da81cd6d49018c194b0542'
            'af50435b448b682285fc75d00733ee5c95acbb3cd935ec22b10659f3a1791942'
            'f2edf835330df99ca52a1b22d976d35fac3cc4d6df90821cf13535ab661b2ccc'
            '3541c10687b5d9e2b11ad3320629002f96b5c755001c193787d9ed582b359eb3'
            '9cb211120babe61c10340fa0951922563a5f77e32f7fbf6546c656ecb8f1a245'
            '279fb055c16b4c19bc8a686dedbd0778c34f3db10c70460ec0cd29f8012232d5')

package() {
	local src="$pkgdir/usr/src/usbpoll-$pkgver"
	install -Dm644 usbpoll.c Makefile -t "$src"
	sed "s/@PKGVER@/$pkgver/" dkms.conf > "$src/dkms.conf"
	chmod 644 "$src/dkms.conf"
	install -Dm644 usbpoll-load.conf "$pkgdir/usr/lib/modules-load.d/usbpoll.conf"
	install -Dm644 usbpoll.conf.example README.md -t "$pkgdir/usr/share/doc/$pkgname"
}

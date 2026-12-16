pkgname=nanokvm-usb
pkgver=1.3.0
pkgrel=1
pkgdesc="allows you to perform maintenance tasks without the need for a keyboard, mouse, or monitor"
arch=('x86_64')
url="https://github.com/sipeed/NanoKVM-USB/"
license=('GPL-3.0-only')
depends=('nodejs-http-server')
makedepends=('git' 'pnpm' 'npm' 'typescript' 'yarn')
optdepends=('chromium: or other browser that supports web-camera and serial port')
source=("git+https://github.com/sipeed/NanoKVM-USB.git#tag=v${pkgver}")
sha256sums=('SKIP')

build() {
	cd "$srcdir/NanoKVM-USB"
	pnpm install --frozen-lockfile --filter @nanokvm/browser...
	pnpm --filter @nanokvm/browser build
}

package() {
	cd "$srcdir/NanoKVM-USB"
	install -dm0755 "$pkgdir"/usr/{bin,share}/
	cp -a ./apps/browser/dist "$pkgdir/usr/share/$pkgname"
	cat >"$pkgdir/usr/bin/nanokvm-usb-browser" <<EOF
#!/bin/bash

cd /usr/share/$pkgname
exec http-server -p 8080 -a localhost
EOF
	chmod 0755 "$pkgdir/usr/bin/nanokvm-usb-browser"
}

# Maintainer: Adrian Petrescu <adrian@apetre.sc>

pkgname=sabaki
pkgver=0.60.3
pkgrel=1
_electron=electron43
pkgdesc='An elegant SGF editor for the game of Go'
arch=('any')
url='https://sabaki.yichuanshen.de/'
license=('MIT')
depends=("$_electron")
makedepends=('npm')
source=("$pkgname-$pkgver.tar.gz::https://github.com/SabakiHQ/Sabaki/archive/v${pkgver}.tar.gz"
        "${pkgname}.desktop")
sha256sums=('0193d9aececdfdd7c136a78c59cd75a1ce11197928eee9395694e30c7dcc0213'
            '616e842eeed85285067c88554f552bb0d8427665d0f6012ebd4b4857efeb65ca')

build() {
  cd Sabaki-$pkgver

  # Use the system electron rather than downloading one
  export ELECTRON_SKIP_BINARY_DOWNLOAD=1
  export PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1
  npm ci --cache "$srcdir/npm-cache"
  npm run bundle
  npx electron-builder --dir \
    -c.electronDist=/usr/lib/$_electron \
    -c.electronVersion="$(< /usr/lib/$_electron/version)"
}

check() {
  cd Sabaki-$pkgver
  npm test
}

package() {
  install -Dm644 Sabaki-$pkgver/dist/linux-unpacked/resources/app.asar "$pkgdir"/usr/lib/$pkgname/app.asar

  install -d "$pkgdir"/usr/bin
  cat > "$pkgdir"/usr/bin/$pkgname <<EOF
#!/bin/sh
exec $_electron /usr/lib/$pkgname/app.asar "\$@"
EOF
  chmod 755 "$pkgdir"/usr/bin/$pkgname

  install -Dm644 Sabaki-$pkgver/logo.png "$pkgdir"/usr/share/pixmaps/$pkgname.png
  install -Dm644 $pkgname.desktop "$pkgdir"/usr/share/applications/$pkgname.desktop
  install -Dm644 Sabaki-$pkgver/LICENSE.md "$pkgdir"/usr/share/licenses/$pkgname/LICENSE.md
}

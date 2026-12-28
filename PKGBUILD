# Maintainer: loathingkernel at cachyos dot org

pkgname=rare-bin
pkgver=1.12.0.247
pkgrel=1
pkgdesc="Open source alternative for Epic Games Launcher, using Legendary"
arch=('x86_64')
url="https://github.com/RareDevs/Rare"
license=('GPL3')
depends=(
  libgcc
)
makedepends=(
)
optdepends=(
  "wine: run Windows games"
  "proton: run Windows games"
)
provides=(${pkgname%-bin})
conflicts=(${pkgname%-bin})
source=("https://github.com/RareDevs/Rare/releases/download/${pkgver}/Rare-${pkgver}-x86_64-linux.zip"
        "https://raw.githubusercontent.com/RareDevs/Rare/refs/tags/${pkgver}/packaging/rare.desktop"
        rare.sh)
sha256sums=('2c3655e0bef5c0007499ef97458ac4a645b2cf44175e08803cdd58ad4fb9ebfa'
            '10a95f1695bca705f49e35e40a1fd98f520aa5e40d7d28af688a065725bac0b1'
            '175c6284247bd9f40b2057d80a33498f8b54d1249468bbb2d0c26b497f912e43')

package() {
  cd Rare-$pkgver-x86_64-linux
  install -Dm755 "$srcdir/rare.sh" "$pkgdir/usr/bin/rare"
  install -Dm644 "$srcdir/${pkgname%-bin}.desktop" "$pkgdir/usr/share/applications/${pkgname%-bin}.desktop"
  install -Dm644 "rare/resources/images/Rare.png" "$pkgdir/usr/share/pixmaps/${pkgname%-bin}.png"
  find . -type f -exec install -Dm 644 "{}" "$pkgdir/opt/rare/{}" \;
  chmod 755 "$pkgdir/opt/rare/Rare.bin"
}


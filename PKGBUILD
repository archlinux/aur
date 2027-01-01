# Maintainer: Utku Helvacı
pkgname=0x40-web
pkgver=5.4
pkgrel=1
pkgdesc="HTML5 clone of the 0x40 Hues Flash: images and colours that change to the music"
arch=('any')
url="https://github.com/mon/0x40-web"
license=('MIT')
depends=('hicolor-icon-theme' 'python' 'xdg-utils')
makedepends=('nodejs' 'npm')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "$pkgname.py"
        "$pkgname.desktop"
        "$pkgname.svg")
sha512sums=('7e40ba8010c05f06fff2ba65f6c9d2fe92241d5d895eab4cbeec301f2eb4c9c8510c695bd0a25bf2d53fd8c73cd29facccb6811384e259673d9662c70b02a60f'
            'c4afe6363f7eaaa302b56d61e732ba26e74fd9226bd9619fb93f7ea409f1a572fdf4411437320006b601c0a12862a200b2dcfec550f4fca84e1813e1ec34d065'
            'a083897918de414d02616181e778b91b89f6ed61c12c673658b4818fe09f8df2e11606e526d76e79ad84c439f89fe4a57965514fc2017a1507ebaf463a50f1cf'
            'aa6e4a483f058564eb5d6766ac9a601f091751513da03edb33b58309445f99ff8be38a0cb903ee9c938aa40d076dd6c4642e6d59ccd3e2b55a8bfc6eac17823a')

prepare() {
  cd "$pkgname-$pkgver"

  # Upstream ships no respacks (songs and images), so load the default ones from
  # the author's site, which allows cross-origin requests
  sed -i 's|"\./respacks/|"https://0x40.mon.im/respacks/|' index.html

  npm ci --cache "$srcdir/npm-cache" --ignore-scripts --no-audit --no-fund

  # webpack would replace this with the absolute path of the build directory
  sed -i 's|import\.meta\.url|location.href|' node_modules/@zip.js/zip.js/lib/zip-fs.js
}

build() {
  cd "$pkgname-$pkgver"
  npx --no webpack
}

package() {
  install -Dm755 "$pkgname.py" "$pkgdir/usr/bin/$pkgname"
  install -Dm644 "$pkgname.desktop" -t "$pkgdir/usr/share/applications/"
  install -Dm644 "$pkgname.svg" -t "$pkgdir/usr/share/icons/hicolor/scalable/apps/"

  cd "$pkgname-$pkgver"
  install -d "$pkgdir/usr/share/webapps"
  cp -r dist "$pkgdir/usr/share/webapps/$pkgname"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

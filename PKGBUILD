# Maintainer: hiruocha <hiruocha[at]outlook[dot]com>

pkgname=bbdown
pkgver=1.7.11
pkgrel=2
pkgdesc='一款命令行式哔哩哔哩下载器'
arch=('x86_64')
url='https://github.com/aliveranme/BBDown'
license=('MIT')
depends=('ffmpeg' 'bento4')
install="$pkgname.install"
makedepends=('dotnet-sdk' 'clang' 'aspnet-targeting-pack')
optdepends=('aria2: 多线程分段下载')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'bbdown-xdg.patch'
        'bbdown.sh')
sha256sums=('1ee1b59a9579021d9ddf12ba79d91fd125c2f78be06814b31ac055eb8e592e07'
            '7fd078e65a4ea7832036a960fe187ea7204cd4417364dbe081f168c7b0bd27e8'
            '2e1d35cc2ac610410d5f6773d24e117aaac42a67cdf08523315ab81edb3ff087')

prepare() {
  cd "BBDown-$pkgver"
  rm -f global.json
  patch -Np1 -i "$srcdir/bbdown-xdg.patch"
}

build() {
  cd "BBDown-$pkgver"
  dotnet publish BBDown/BBDown.csproj \
    -c Release -r linux-x64 --self-contained -o publish
}

package() {
  cd "BBDown-$pkgver"
  install -Dm755 publish/BBDown "$pkgdir/usr/lib/BBDown/BBDown"
  install -Dm644 publish/device.wvd "$pkgdir/usr/lib/BBDown/device.wvd"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm755 "$srcdir/bbdown.sh" "$pkgdir/usr/bin/BBDown"
  ln -s BBDown "$pkgdir/usr/bin/bbdown"
}

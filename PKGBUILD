pkgname=kids-free-games-bin
pkgver=0.1.6
pkgrel=1
pkgdesc='Ad-free versions of popular free mobile games in one app, for children'
arch=('x86_64' 'aarch64')
url='https://github.com/v0l/kids-free-games'
license=('GPL-3.0-or-later')
depends=(glibc alsa-lib gcc-libs wayland libxcb libxkbcommon libxkbcommon-x11 libx11 libxcursor libxrandr libxi vulkan-icd-loader)
provides=('kids-free-games')
conflicts=('kids-free-games')
options=('!debug')
_asset=kids_games-v$pkgver
source_x86_64=("$_asset-x86_64-unknown-linux-gnu.tar.gz::https://github.com/v0l/kids-free-games/releases/download/v$pkgver/$_asset-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$_asset-aarch64-unknown-linux-gnu.tar.gz::https://github.com/v0l/kids-free-games/releases/download/v$pkgver/$_asset-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('7c4464a4210257f7cd868ac2977b130c319d0dde9f78fa3b1d2a7af586b87298')
sha256sums_aarch64=('5aeb0f47ab86991cdefbda8dbbca8c470deec33838e6e7c83851b5d8a674d297')

package() {
    cd "$srcdir/$_asset-$CARCH-unknown-linux-gnu"
    install -Dm755 kids_games "$pkgdir/usr/bin/kids-free-games"
    install -d "$pkgdir/usr/share/kids-free-games"
    cp -r assets "$pkgdir/usr/share/kids-free-games/assets"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    install -Dm644 kids-free-games.desktop "$pkgdir/usr/share/applications/kids-free-games.desktop"
    install -Dm644 kids-free-games.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/kids-free-games.png"
}

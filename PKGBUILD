# Maintainer: Sokpiseth Thin <sokpiseth.thin@gmail.com>

pkgname=redline-bin
_ver=0.0.1-alpha
pkgver=${_ver/-/}
pkgrel=1
pkgdesc="Word processor for Wayland that opens and saves Word files (alpha)"
arch=('x86_64')
url="https://github.com/qwlp/redline"
license=('MIT AND Unicode-3.0 AND (MIT OR Apache-2.0)')
depends=('glibc>=2.44' 'libgcc' 'wayland' 'libxkbcommon' 'libxcb' 'harfbuzz' 'fontconfig' 'freetype2' 'vulkan-icd-loader' 'vulkan-driver' 'hicolor-icon-theme')
optdepends=('espeak-ng: read text aloud')
provides=('redline')
conflicts=('redline')
options=('!strip' '!debug')
_dir="redline-$_ver-x86_64-linux"
source=("$url/releases/download/v$_ver/$_dir.tar.gz")
sha256sums=('2a336aa50d9666005074f7d7082b18431da315ddbd2c8604cecd35dfd06c9314')

package() {
    cd "$_dir"
    install -Dm755 bin/redline "$pkgdir/usr/bin/redline"
    install -Dm644 share/applications/redline.desktop "$pkgdir/usr/share/applications/redline.desktop"
    install -Dm644 share/icons/hicolor/scalable/apps/redline.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/redline.svg"
    install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" share/licenses/redline/*
}

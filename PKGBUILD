# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=panda-reader-bin
_pkgname=panda-reader
pkgver=0.2.14
pkgrel=1
pkgdesc="A fast, local-first RSS reader built with Rust and GPUI"
arch=('x86_64')
url="https://yuhangch.github.io/panda-reader/"
license=('MIT' 'OFL-1.1' 'Apache-2.0')
depends=('gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'hicolor-icon-theme')
optdepends=(
    'wayland: Wayland sessions'
    'xdg-desktop-portal: file picker for OPML import/export and backups'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
_gh="https://github.com/yuhangch/panda-reader"
source=(
    "$_pkgname.desktop"
    "$_pkgname-$pkgver.png::https://raw.githubusercontent.com/yuhangch/panda-reader/v$pkgver/apps/panda-reader/assets/app-icon.png"
)
source_x86_64=("$_gh/releases/download/v$pkgver/$_pkgname-$pkgver-linux-x86_64.tar.gz")

sha256sums=(
    '254e1f6b554419c4a28586882d79e568deebb3eadb0e179896ff94f28b58298e'
    'b58e19a98ba01f9cb801edf8b6272388371d3d883a313fae00d07e04ae4a89a2'
)
sha256sums_x86_64=('43e10187c7456220b4855c53418211e703dbc46d0301a3839b055c34276c15d5')

package() {
    install -Dm644 $_pkgname.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 $_pkgname-$pkgver.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"

    cd $_pkgname-$pkgver-linux-$CARCH
    install -Dm755 $_pkgname "$pkgdir/usr/bin/$_pkgname"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE THIRD_PARTY_NOTICES.md THIRD_PARTY_LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
    cp -r --no-preserve=mode THIRD_PARTY_ASSET_LICENSES "$pkgdir/usr/share/licenses/$pkgname/"
}

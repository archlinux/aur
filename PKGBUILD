# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=panda-reader-bin
_pkgname=panda-reader
pkgver=0.2.15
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

b2sums=(
    'f8ef69f7e471174a5f5a64a4d634ecf6de332ced38b525ea273589a07cecfbd887a08b51f3e8929d8fd365e47df5915d536ffcdf39334a68d38a77adcf5298af'
    '77784b04430b0ad02ce2b90f693cbedd9adc052275b4bf438df3f57cfb601e2b62b5c8f106bf4879855d9b1422fb82e11d35ed18ccb2c4c3d41c72f0202c3c9f'
)
b2sums_x86_64=('f0cde03b532f248c92367b738448a0805c2976e254d1776c0d1caaa0799b09273041cc34d814661456ce9daf71fc711fd312416a4f037fc81641bdba8c46aca8')

package() {
    install -Dm644 $_pkgname.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 $_pkgname-$pkgver.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_pkgname.png"

    cd $_pkgname-$pkgver-linux-$CARCH
    install -Dm755 $_pkgname "$pkgdir/usr/bin/$_pkgname"
    install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
    install -Dm644 LICENSE THIRD_PARTY_NOTICES.md THIRD_PARTY_LICENSES.txt -t "$pkgdir/usr/share/licenses/$pkgname/"
    cp -r --no-preserve=mode THIRD_PARTY_ASSET_LICENSES "$pkgdir/usr/share/licenses/$pkgname/"
}

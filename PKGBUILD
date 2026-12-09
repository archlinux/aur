# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>
pkgname=getcat-bin
_pkgname=getcat
pkgver=1.4.0
pkgrel=1
pkgdesc="Native GPU-rendered HTTP API client built with Rust and GPUI"
arch=('x86_64' 'aarch64')
url="https://getcat.io/"
license=('Apache-2.0')
depends=('gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'hicolor-icon-theme')
optdepends=('wayland: Wayland sessions')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
_gh="https://github.com/finch-xu/GetCat"
source=("top.catonthe.getcat.desktop"
        "https://raw.githubusercontent.com/finch-xu/GetCat/v$pkgver/crates/getcat-app/assets/logo/getcat.png")
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$_gh/releases/download/v$pkgver/GetCat-linux-x64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$_gh/releases/download/v$pkgver/GetCat-linux-arm64.tar.gz")

sha256sums=(
    'a3b71947d6a4f47053b527ba8d73751789968d53657e3157382eb801f764ef37'
    'cd6440a7cc9c45ec79cb13d8b0730485927b46619efeb6e3e6fe51a30a79039b'
)
sha256sums_x86_64=('116b602edbf9ca563c666f4879f8495b8da52f5aec21d50c785d845c7df5076c')
sha256sums_aarch64=('60d65641aeb51b087c6a01544e4ee70f30f5c322f77a38d125f503fcfc18fe90')

package() {
    install -Dm755 getcat "$pkgdir/usr/bin/getcat"
    install -Dm644 top.catonthe.getcat.desktop -t "$pkgdir/usr/share/applications/"
    install -Dm644 getcat.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/getcat.png"
    install -Dm644 LICENSE THIRD-PARTY.md -t "$pkgdir/usr/share/licenses/$pkgname/"
}

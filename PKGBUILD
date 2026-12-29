# Maintainer: Vyacheslav Konovalov <🦀vk@protonmail.com>

pkgname=barsql-bin
_pkgname=barsql
pkgver=1.4.5
pkgrel=1
pkgdesc="Fast, local-first SQL client for PostgreSQL, MySQL/MariaDB, SQL Server, ClickHouse, SQLite and Turso"
arch=('x86_64' 'aarch64')
url="https://barsql.bare7a.eu/"
license=('GPL-3.0-only')
depends=('gcc-libs' 'glibc' 'libxcb' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'hicolor-icon-theme')
optdepends=('wayland: Wayland sessions')
provides=("$_pkgname")
conflicts=("$_pkgname")
options=('!strip' '!debug')
_raw="https://raw.githubusercontent.com/Bare7a/BarSQL/v$pkgver"
_github="https://github.com/Bare7a/BarSQL/releases/download/v$pkgver"
source=(
    "$_pkgname.desktop::$_raw/packaging/linux/BarSQL.desktop"
    "$_raw/packaging/linux/barsql-128.png"
    "$_raw/packaging/linux/barsql-256.png"
    "$_raw/packaging/linux/barsql-512.png"
)
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::$_github/BarSQL-linux-amd64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::$_github/BarSQL-linux-arm64.tar.gz")

b2sums=(
    '1489e878ae26b06b70752efc03275b0f9b1f87882d77b4c7aab97c48e3ddcf84a9dabca0097fc3b43d6c0d4557b69aabc609c37ea6cbdd99f80f20030a2023d0'
    'c9f6770d5c1a52f958804c169f3abd363ae75d85dc974b81a45c949ce9ede67c5d72c28599ccb7ff4692ae6acf26a2b12d97db111d85110fd701d8de99cefcae'
    'eb3b1b5454d5e11bc42a5f0594027809da15df7c30788b492d53cacef6ef089bfe1d4f369032e2b4ce2eda2133d701c4c28d81b5a2825d9b8d2fd4573935cab8'
    'e173addb57a3b7fe0e2e3d57b3e6ede40b39bf0262b52d9d033ca28967a5ece4fe8f22d89bc2ac82db0b6ab4b0f9a4982461b64323db88a4fe2cd7393ad438cc'
)
b2sums_x86_64=('cf72d028ab98be4958816c6ee28d607dcc1fcb2dfe8487db4f96f608e4f46a23933f2f9e2661b2379147e0ae49f7244746959627b891bb201e691135b317102a')
b2sums_aarch64=('e3843b53d15e1e82024eb4a82f4d019557442f141417031f3e9d0ccc27304bb7cb38d9f61f3d3f3415031f03d87b5b228815093bb1329dc157f5d0ecd3e64300')

package() {
    install -Dm755 BarSQL "$pkgdir/usr/bin/BarSQL"
    install -Dm644 "$_pkgname.desktop" "$pkgdir/usr/share/applications/BarSQL.desktop"
    for size in 128 256 512; do
        install -Dm644 "$_pkgname-$size.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/BarSQL.png"
    done
}

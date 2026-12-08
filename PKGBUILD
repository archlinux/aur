pkgname=barsql-bin
_pkgname=barsql
pkgver=1.3.2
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
source=("$_pkgname.desktop::$_raw/packaging/linux/BarSQL.desktop"
        "$_raw/packaging/linux/barsql-128.png"
        "$_raw/packaging/linux/barsql-256.png"
        "$_raw/packaging/linux/barsql-512.png")
source_x86_64=("$_pkgname-$pkgver-x86_64.tar.gz::https://github.com/Bare7a/BarSQL/releases/download/v$pkgver/BarSQL-linux-amd64.tar.gz")
source_aarch64=("$_pkgname-$pkgver-aarch64.tar.gz::https://github.com/Bare7a/BarSQL/releases/download/v$pkgver/BarSQL-linux-arm64.tar.gz")

sha256sums=('2f4f33775c07ad556eb4146930a042b6592dc31646cbaf61130a0f8d53ffbf4c'
            '2c82a4a5a35c9d0a8d37271d79523c25c3d3593a50e74f0e542ade90ffa54ca6'
            '57d8a040cb053f718f8990ec80f24e37eb6957756b4b2e89f969bfe4688655ae'
            '26002d20cba396dce6dae6e68d6182d33e6549ac5f1d973493ac6ce002e8c447')
sha256sums_x86_64=('2fd57cf4eb6df4446860058978901bc7f5286f6e8b9ef90ba919238d0ce82144')
sha256sums_aarch64=('31a7db0e879e65ede93ff2662d19b0c630a358f2d353d6f3c86a1d2c01e1d801')

package() {
    install -Dm755 BarSQL "$pkgdir/usr/bin/BarSQL"
    install -Dm644 "$_pkgname.desktop" "$pkgdir/usr/share/applications/BarSQL.desktop"
    for size in 128 256 512; do
        install -Dm644 "$_pkgname-$size.png" \
            "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/BarSQL.png"
    done
}

# Maintainer: Ridho Aulia' Rahman <edoaurahman@gmail.com>
pkgname=dbrust-bin
pkgver=0.1.8
pkgrel=1
pkgdesc="Lightweight database desktop client (PostgreSQL, SQL Server, ClickHouse, Redis, MongoDB, SQLite) - prebuilt"
arch=('x86_64')
url="https://github.com/edoaurahman/DbRust"
license=('MIT')
depends=('gcc-libs' 'glibc' 'openssl' 'zlib' 'zstd' 'brotli'
         'libxkbcommon' 'hicolor-icon-theme')
optdepends=('vulkan-icd-loader: GPU rendering via Vulkan'
            'libglvnd: GPU rendering via OpenGL'
            'wayland: Wayland session support'
            'libx11: X11 session support'
            'gnome-keyring: save passwords in the OS keyring (or KeePassXC/KWallet with Secret Service)'
            'zenity: file picker (SQLite, export)'
            'kdialog: file picker (SQLite, export) on KDE')
provides=('dbrust')
conflicts=('dbrust')
options=('!strip' '!debug')
source=("$url/releases/download/v$pkgver/dbrust-$pkgver-x86_64-linux.tar.gz")
sha256sums=('ac657df38d0510c3fe590d164bb2cb998378ea48d6560175067895e00380fe28')

package() {
  cd "dbrust-$pkgver-x86_64-linux"
  install -Dm755 dbrust -t "$pkgdir/usr/bin/"
  install -Dm644 dbrust.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 dbrust.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/dbrust.svg"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}

# Maintainer: Ridho Aulia' Rahman <edoaurahman@gmail.com>
pkgname=dbrust-bin
pkgver=0.1.6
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
sha256sums=('d57476c8c5fcae116c5476ae5b77e16f6fa45deb7ff8ffb28456bf1aa149099b')

package() {
  cd "dbrust-$pkgver-x86_64-linux"
  install -Dm755 dbrust -t "$pkgdir/usr/bin/"
  install -Dm644 dbrust.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 dbrust.svg "$pkgdir/usr/share/icons/hicolor/scalable/apps/dbrust.svg"
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname/"
}

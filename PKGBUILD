# Maintainer: xiyivan <sunnyxiayf at 126 dot com>

pkgname=sumatrapdf-bin
pkgver=26.12.25.1
pkgrel=1
pkgdesc="PDF, ePub, MOBI, CHM, XPS, DjVu, CBZ and CBR viewer"
arch=('x86_64')
url="https://www.sumatrapdfreader.org/"
license=('GPL-3.0-or-later')
# same list as upstream's own Arch package; update.sh checks that it still is
depends=(
  'cairo'
  'curl'
  'fontconfig'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'harfbuzz'
  'libgcc'
  'libstdc++'
  'libx11'
  'libxcursor'
  'libxext'
  'libxi'
  'libxrandr'
  'openssl'
  'pango'
)
optdepends=(
  'xdg-utils: open links and folders'
  'webkit2gtk-4.1: HTML and CHM files as web pages'
)
provides=("sumatrapdf=$pkgver")
conflicts=('sumatrapdf')
# upstream's binary is already stripped
options=('!strip' '!debug')
# Upstream's Arch package, not the .tar.xz: that one is built on Ubuntu 22.04
# and needs OpenSSL 3, this one is linked against Arch's current libraries.
source=("https://www.sumatrapdfreader.org/dlng/linux/$pkgver/sumatrapdf-$pkgver-1-x86_64.pkg.tar.zst")
sha256sums=('5f4cb69994667158ff21fc328ac84ff10972d50740da973e201b0c32a4ce12d3')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"

  # Tells the app how it was installed. With upstream's "Kind: arch" its
  # built-in updater would install the sumatrapdf package over this one with
  # pacman -U; with "aur" it opens the AUR page instead.
  printf 'Kind: aur\nKey: arch-x86_64\n' > "$pkgdir/usr/share/sumatrapdf/package.txt"
}

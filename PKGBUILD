# Maintainer: Simone Felici <felicisimone9@gmail.com>

pkgname=zournal-git
pkgver='r159.d15118c'
pkgrel=1
pkgdesc="A journal app for detective games"
arch=('x86_64' 'aarch64')
url="https://github.com/SimoneFelici/Zournal"
license=('MIT')
depends=('glibc')
optdepends=('zenity: file dialog for importing projects (GTK)'
            'kdialog: file dialog for importing projects (KDE)')
makedepends=('git' 'zig>=0.17.1')
source=("git+${url}.git")
sha256sums=('SKIP')
provides=('zournal')
conflicts=('zournal')

pkgver() {
  cd "$srcdir/Zournal"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

build() {
  cd "$srcdir/Zournal"
  zig build -Doptimize=ReleaseSafe
}

package() {
  cd "$srcdir/Zournal"

  install -Dm755 "zig-out/bin/zournal" "$pkgdir/usr/bin/zournal"
  install -Dm644 "resources/zournal.desktop" "$pkgdir/usr/share/applications/zournal.desktop"
  install -Dm644 "resources/zournal.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/zournal.png"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

pkgname=zournal-git
pkgver=r59.a3e0713
pkgrel=1
pkgdesc="A journal app for detective games"
arch=('x86_64' 'aarch64')
url="https://github.com/SimoneFelici/Zournal"
license=('MIT')
makedepends=('git' 'zig>=0.17.0')
source=("git+${url}.git")
sha256sums=('SKIP')
provides=('zournal')
conflicts=('zournal-bin')

pkgver() {
  cd "$srcdir/Zournal"
  printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "$srcdir/Zournal"
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build --fetch=all
}

build() {
  cd "$srcdir/Zournal"
  ZIG_GLOBAL_CACHE_DIR="$srcdir/zig-global-cache" zig build -Doptimize=ReleaseSafe
}

package() {
  cd "$srcdir/Zournal"

  install -Dm755 "zig-out/bin/zournal" "$pkgdir/usr/bin/zournal"
  install -Dm644 "resources/zournal.desktop" "$pkgdir/usr/share/applications/zournal.desktop"
  install -Dm644 "resources/zournal.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/zournal.png"
  install -Dm644 "LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

pkgname=zestportal
pkgver=0.1.1
_tag=v0.1.1
pkgrel=1
pkgdesc="Desktop portal for zestwm: screen sharing, screenshots, settings and dialogs"
arch=('x86_64')
url="https://github.com/lemonxah/zestportal"
license=('MIT')
options=('!lto' '!debug')
depends=(
  'glib2'
  'glibc'
  'gsettings-desktop-schemas'
  'libgcc'
  'libpipewire'
  'libxkbcommon'
  'mesa'
  'pipewire'
  'xdg-desktop-portal'
  'zestwm'
)
optdepends=(
  'cups: print from programs'
  'zestfiles: file dialogs of programs'
  'zestsecrets: secrets of sandboxed programs'
  'zestshell: notifications, wallpaper and the theme of the dialogs'
)
makedepends=('cargo' 'clang' 'git' 'pkgconf')
provides=('xdg-desktop-portal-gtk' 'xdg-desktop-portal-impl')
backup=('etc/xdg/xdg-desktop-portal/zestwm-portals.conf')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/$_tag.tar.gz")
sha256sums=('f28fd6e429fbdf49b7a6594108a69a36c933795aa8fa68eb286678e024a4b40d')

prepare() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "$pkgname-${_tag#v}"
  export RUSTUP_TOOLCHAIN=stable
  export CARGO_TARGET_DIR="${ZESTPORTAL_TARGET_DIR:-target}"
  cargo build --frozen --release
}

package() {
  cd "$pkgname-${_tag#v}"
  pkg/stage.sh "$pkgdir/usr" "${ZESTPORTAL_TARGET_DIR:-target}/release"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

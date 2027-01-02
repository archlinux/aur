# Maintainer: Utku Helvacı

pkgname=swf-thumbnailer
pkgver=0.1.0
pkgrel=1
pkgdesc='Flash (SWF) thumbnails for Dolphin, Nautilus and other file managers, via Ruffle'
arch=('x86_64')
_repo=swf_thumbnailer_ruffle
url="https://github.com/utku-helvaci/$_repo"
license=('MIT')
# Vulkan is loaded at run time, so namcap does not see it.
depends=('glibc' 'libgcc' 'vulkan-icd-loader')
# Ruffle's build needs Java for its ActionScript 3 library.
makedepends=('cargo' 'git' 'java-runtime-headless')
optdepends=('libglvnd: OpenGL rendering where no Vulkan driver works')
# With debug symbols the build takes twice the memory and disk space.
options=('!debug')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('1bc9c1407038c1d44a9ce6e5119f8de7f43a78c9f6833b9be412df972a7e1997')

prepare() {
  cd "$_repo-$pkgver"
  cargo fetch --locked --target host-tuple
}

build() {
  cd "$_repo-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo build --frozen --release
}

# The tests that render are skipped where there is no GPU, as in a clean chroot.
check() {
  cd "$_repo-$pkgver"
  export CARGO_TARGET_DIR=target
  cargo test --frozen --release
}

package() {
  cd "$_repo-$pkgver"
  make DESTDIR="$pkgdir" PREFIX=/usr install
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}

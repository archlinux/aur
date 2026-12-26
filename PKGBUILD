# Maintainer: John Mylchreest <jmylchreest@gmail.com>
pkgname=clipferry-git
pkgver=0.0.4dev10
pkgrel=1
pkgdesc='On-demand clipboard bridge between X11 and Wayland for xwayland-satellite'
arch=(x86_64 aarch64)
url="https://github.com/jmylchreest/clipferry"
license=(MIT)
depends=(gcc-libs)
makedepends=(cargo git)
provides=(clipferry)
conflicts=(clipferry)
_helper=02e753e54d6c8b2fce4905083af46950d1a94aaf
source=(
    "clipferry::git+$url.git"
    "git-version-$_helper.sh::https://raw.githubusercontent.com/jmylchreest/gha/$_helper/git-version.sh"
)
sha256sums=(
    'SKIP'
    '9b23d77c6f20a07af22c419854b981388ade609d7da4ed496c264e61b2d272ab'
)

pkgver() {
    source "$srcdir/git-version-$_helper.sh" || return 1
    arch_pkgver "$srcdir/clipferry"
}

build() {
  cd clipferry
  cargo build --locked --release
}

check() {
  cd clipferry
  cargo test --locked --release
}

package() {
  cd clipferry
  install -Dm755 target/release/clipferry "$pkgdir/usr/bin/clipferry"
  install -Dm644 contrib/clipferry.service "$pkgdir/usr/lib/systemd/user/clipferry.service"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
}

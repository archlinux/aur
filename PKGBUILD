# Maintainer: CPT-Dawn <ping@cptdawn.dev>
pkgname=vellum-bin
pkgver=2.0.4
pkgrel=1
pkgdesc="Featherweight Wayland wallpaper daemon: 2.5 MiB idle, zero wakeups, smooth transitions, rotation and a TUI (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/CPT-Dawn/Vellum"
license=('MIT OR Apache-2.0')
depends=('glibc' 'libgcc')
provides=('vellum')
conflicts=('vellum' 'vellum-git')
options=('!debug' '!strip')
_version=2.0.4
_tag=v2.0.4
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::$url/releases/download/$_tag/vellum-$_version-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::$url/releases/download/$_tag/vellum-$_version-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('4408b585cfeed75b0308366abbf4c073dcce2e1dfb3fc8c9ed6fb24bbda1522b')
sha256sums_aarch64=('1dade0c60b9cd50e7657d294e7b16c8c163d1399bbd715063c3f7af167374e41')

package() {
  cd "vellum-$_version-$CARCH-unknown-linux-gnu"
  install -Dm755 vellum vellumd -t "$pkgdir/usr/bin"
  install -Dm644 vellumd.service -t "$pkgdir/usr/lib/systemd/user"

  install -Dm644 completions/vellum.bash \
    "$pkgdir/usr/share/bash-completion/completions/vellum"
  install -Dm644 completions/_vellum -t "$pkgdir/usr/share/zsh/site-functions"
  install -Dm644 completions/vellum.fish -t "$pkgdir/usr/share/fish/vendor_completions.d"
  install -Dm644 man/*.1 -t "$pkgdir/usr/share/man/man1"

  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 LICENSE-MIT LICENSE-APACHE -t "$pkgdir/usr/share/licenses/$pkgname"
}

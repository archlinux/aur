# Maintainer: SignalRidge <support@signalridge.com>
pkgname=mare-bin
pkgver=1.2.2
pkgrel=1
pkgdesc="Hyperextensible AI coding agent harness (Rust core, Lua 5.5 plugins)"
arch=('x86_64' 'aarch64')
url="https://github.com/signalridge/mare"
license=('Apache-2.0')
optdepends=('bubblewrap: Linux sandbox isolation')
provides=('mare')
conflicts=('mare')
source_x86_64=("mare-1.2.2-x86_64.tar.gz::https://github.com/signalridge/mare/releases/download/v1.2.2/mare-v1.2.2-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("mare-1.2.2-aarch64.tar.gz::https://github.com/signalridge/mare/releases/download/v1.2.2/mare-v1.2.2-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('c09abb6f2dd7f4028af294533a9fd166c283b7370a8332cb30273e171157419e')
sha256sums_aarch64=('b6c283a1b8e19dfdf952b4c940736da64e0ca246a803b88a52b9260c72b81c36')

package() {
  local target_arch="$CARCH"
  local dir="$srcdir/mare-v1.2.2-$target_arch-unknown-linux-musl"
  install -Dm755 "$dir/mare" "$pkgdir/usr/bin/mare"
  install -Dm644 "$dir/LICENSE" "$pkgdir/usr/share/licenses/mare-bin/LICENSE"
  install -Dm644 "$dir/THIRD_PARTY_NOTICES.md" "$pkgdir/usr/share/licenses/mare-bin/THIRD_PARTY_NOTICES.md"
  install -Dm644 "$dir/licenses/cordis-LICENSE" "$pkgdir/usr/share/licenses/mare-bin/cordis-LICENSE"
  install -Dm644 "$dir/licenses/RUST-THIRD-PARTY-NOTICES.txt" "$pkgdir/usr/share/licenses/mare-bin/RUST-THIRD-PARTY-NOTICES.txt"
  install -Dm644 "$dir/README.md" "$pkgdir/usr/share/doc/mare-bin/README.md"
}

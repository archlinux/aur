# Maintainer: SignalRidge <support@signalridge.com>
pkgname=mare-bin
pkgver=1.1.1
pkgrel=1
pkgdesc="Hyperextensible AI coding agent harness (Rust core, Lua 5.5 plugins)"
arch=('x86_64' 'aarch64')
url="https://github.com/signalridge/mare"
license=('Apache-2.0')
optdepends=('bubblewrap: Linux sandbox isolation')
provides=('mare')
conflicts=('mare')
source_x86_64=("mare-1.1.1-x86_64.tar.gz::https://github.com/signalridge/mare/releases/download/v1.1.1/mare-v1.1.1-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("mare-1.1.1-aarch64.tar.gz::https://github.com/signalridge/mare/releases/download/v1.1.1/mare-v1.1.1-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('a08d3d3e93ea411cd38c4fafbccc8be7d03eba3fac912cce8e7ec5216d050a23')
sha256sums_aarch64=('224ae09cb629ab74e9e597ff4c90c8fb54f0d91a731f5b50578840c2b6dc57a9')

package() {
  local target_arch="$CARCH"
  local dir="$srcdir/mare-v1.1.1-$target_arch-unknown-linux-musl"
  install -Dm755 "$dir/mare" "$pkgdir/usr/bin/mare"
  install -Dm644 "$dir/LICENSE" "$pkgdir/usr/share/licenses/mare-bin/LICENSE"
  install -Dm644 "$dir/THIRD_PARTY_NOTICES.md" "$pkgdir/usr/share/licenses/mare-bin/THIRD_PARTY_NOTICES.md"
  install -Dm644 "$dir/licenses/cordis-LICENSE" "$pkgdir/usr/share/licenses/mare-bin/cordis-LICENSE"
  install -Dm644 "$dir/licenses/RUST-THIRD-PARTY-NOTICES.txt" "$pkgdir/usr/share/licenses/mare-bin/RUST-THIRD-PARTY-NOTICES.txt"
  install -Dm644 "$dir/README.md" "$pkgdir/usr/share/doc/mare-bin/README.md"
}

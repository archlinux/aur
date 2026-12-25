# Maintainer: SignalRidge <support@signalridge.com>
pkgname=mare-bin
pkgver=1.3.0
pkgrel=1
pkgdesc="Hyperextensible AI coding agent harness (Rust core, Lua 5.5 plugins)"
arch=('x86_64' 'aarch64')
url="https://github.com/signalridge/mare"
license=('Apache-2.0')
optdepends=('bubblewrap: Linux sandbox isolation')
provides=('mare')
conflicts=('mare')
source_x86_64=("mare-1.3.0-x86_64.tar.gz::https://github.com/signalridge/mare/releases/download/v1.3.0/mare-v1.3.0-x86_64-unknown-linux-musl.tar.gz")
source_aarch64=("mare-1.3.0-aarch64.tar.gz::https://github.com/signalridge/mare/releases/download/v1.3.0/mare-v1.3.0-aarch64-unknown-linux-musl.tar.gz")
sha256sums_x86_64=('45106f788c1bd10f4df67dee0b5b4fd71cfb56990f32ece75e1f1ae5f7f61dd1')
sha256sums_aarch64=('40a01b522f88f4b20be06411e9295d81b1dc7c855527e983a06ad0052e080daf')

package() {
  local target_arch="$CARCH"
  local dir="$srcdir/mare-v1.3.0-$target_arch-unknown-linux-musl"
  install -Dm755 "$dir/mare" "$pkgdir/usr/bin/mare"
  install -Dm644 "$dir/LICENSE" "$pkgdir/usr/share/licenses/mare-bin/LICENSE"
  install -Dm644 "$dir/THIRD_PARTY_NOTICES.md" "$pkgdir/usr/share/licenses/mare-bin/THIRD_PARTY_NOTICES.md"
  install -Dm644 "$dir/licenses/cordis-LICENSE" "$pkgdir/usr/share/licenses/mare-bin/cordis-LICENSE"
  install -Dm644 "$dir/licenses/RUST-THIRD-PARTY-NOTICES.txt" "$pkgdir/usr/share/licenses/mare-bin/RUST-THIRD-PARTY-NOTICES.txt"
  install -Dm644 "$dir/README.md" "$pkgdir/usr/share/doc/mare-bin/README.md"
}

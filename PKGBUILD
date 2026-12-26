# Maintainer: Project maintainers
pkgname=rosec-provider-keepassxc-file-bin
pkgver=0.2.5
pkgrel=1
pkgdesc='Experimental read-only KeePassXC file provider for rosec'
url=https://github.com/jmylchreest/rosec
arch=(any)
license=(MIT)
depends=(rosec)
provides=(rosec-provider-keepassxc-file)
conflicts=(rosec-provider-keepassxc-file)

source=(rosec-provider-keepassxc-file-bin-0.2.5-any-rosec-provider-keepassxc-file-0.2.5.wasm.tar.gz::https://github.com/jmylchreest/rosec/releases/download/v0.2.5/rosec-provider-keepassxc-file-0.2.5.wasm.tar.gz)
sha256sums=(9d4f52eefab53d43fb716090a73fd509382990732ea9850feee0100262bd8317)

package() {
  install -Dm644 "$srcdir/rosec_keepassxc_file.wasm" "$pkgdir/usr/lib/rosec/providers/rosec_keepassxc_file.wasm"
  install -Dm644 "$srcdir/rosec_keepassxc_file.wasm.policy.toml" "$pkgdir/usr/lib/rosec/providers/rosec_keepassxc_file.wasm.policy.toml"
  install -Dm644 "$srcdir/rosec_keepassxc_file.wasm.minisig" "$pkgdir/usr/lib/rosec/providers/rosec_keepassxc_file.wasm.minisig"
}

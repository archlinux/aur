# Maintainer: Project maintainers
pkgname=rosec-provider-gnome-keyring-bin
pkgver=0.2.5
pkgrel=1
pkgdesc='Read-only GNOME Keyring provider for rosec'
url=https://github.com/jmylchreest/rosec
arch=(any)
license=(MIT)
depends=(rosec)
provides=(rosec-provider-gnome-keyring)
conflicts=(rosec-provider-gnome-keyring)

source=(rosec-provider-gnome-keyring-bin-0.2.5-any-rosec-provider-gnome-keyring-0.2.5.wasm.tar.gz::https://github.com/jmylchreest/rosec/releases/download/v0.2.5/rosec-provider-gnome-keyring-0.2.5.wasm.tar.gz)
sha256sums=(c98c0b927ee6ea6b11ef36bc9105901f965911e9d4f790ce228938133614b6af)

package() {
  install -Dm644 "$srcdir/rosec_gnome_keyring.wasm" "$pkgdir/usr/lib/rosec/providers/rosec_gnome_keyring.wasm"
  install -Dm644 "$srcdir/rosec_gnome_keyring.wasm.policy.toml" "$pkgdir/usr/lib/rosec/providers/rosec_gnome_keyring.wasm.policy.toml"
  install -Dm644 "$srcdir/rosec_gnome_keyring.wasm.minisig" "$pkgdir/usr/lib/rosec/providers/rosec_gnome_keyring.wasm.minisig"
}

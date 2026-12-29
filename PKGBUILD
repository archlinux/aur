# Maintainer: Project maintainers
pkgname=rosec-provider-gnome-keyring-bin
pkgver=0.2.6
pkgrel=1
pkgdesc='Read-only GNOME Keyring provider for rosec'
url=https://github.com/jmylchreest/rosec
arch=(any)
license=(MIT)
depends=(rosec)
provides=(rosec-provider-gnome-keyring)
conflicts=(rosec-provider-gnome-keyring)

source=(rosec-provider-gnome-keyring-bin-0.2.6-any-rosec-provider-gnome-keyring-0.2.6.wasm.tar.gz::https://github.com/jmylchreest/rosec/releases/download/v0.2.6/rosec-provider-gnome-keyring-0.2.6.wasm.tar.gz)
sha256sums=(9708dcc222306e0771ae33ca8b8fcae20be84f445f6a6dd7cf993af08f85f8f9)

package() {
  install -Dm644 "$srcdir/rosec_gnome_keyring.wasm" "$pkgdir/usr/lib/rosec/providers/rosec_gnome_keyring.wasm"
  install -Dm644 "$srcdir/rosec_gnome_keyring.wasm.policy.toml" "$pkgdir/usr/lib/rosec/providers/rosec_gnome_keyring.wasm.policy.toml"
  install -Dm644 "$srcdir/rosec_gnome_keyring.wasm.minisig" "$pkgdir/usr/lib/rosec/providers/rosec_gnome_keyring.wasm.minisig"
}

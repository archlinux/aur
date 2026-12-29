# Maintainer: Project maintainers
pkgname=rosec-provider-bitwarden-pm-bin
pkgver=0.2.6
pkgrel=1
pkgdesc='Bitwarden Password Manager provider for rosec with sync and SSH keys'
url=https://github.com/jmylchreest/rosec
arch=(any)
license=(MIT)
depends=(rosec)
provides=(rosec-provider-bitwarden-pm)
conflicts=(rosec-provider-bitwarden-pm)

source=(rosec-provider-bitwarden-pm-bin-0.2.6-any-rosec-provider-bitwarden-pm-0.2.6.wasm.tar.gz::https://github.com/jmylchreest/rosec/releases/download/v0.2.6/rosec-provider-bitwarden-pm-0.2.6.wasm.tar.gz)
sha256sums=(f630e57f51eb72aeabc7069777b12c69052e54399254a54f57509e6cabc2c0b9)

package() {
  install -Dm644 "$srcdir/rosec_bitwarden_pm.wasm" "$pkgdir/usr/lib/rosec/providers/rosec_bitwarden_pm.wasm"
  install -Dm644 "$srcdir/rosec_bitwarden_pm.wasm.policy.toml" "$pkgdir/usr/lib/rosec/providers/rosec_bitwarden_pm.wasm.policy.toml"
  install -Dm644 "$srcdir/rosec_bitwarden_pm.wasm.minisig" "$pkgdir/usr/lib/rosec/providers/rosec_bitwarden_pm.wasm.minisig"
}

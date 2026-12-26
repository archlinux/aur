# Maintainer: Project maintainers
pkgname=rosec-provider-bitwarden-pm-bin
pkgver=0.2.5
pkgrel=1
pkgdesc='Bitwarden Password Manager provider for rosec with sync and SSH keys'
url=https://github.com/jmylchreest/rosec
arch=(any)
license=(MIT)
depends=(rosec)
provides=(rosec-provider-bitwarden-pm)
conflicts=(rosec-provider-bitwarden-pm)

source=(rosec-provider-bitwarden-pm-bin-0.2.5-any-rosec-provider-bitwarden-pm-0.2.5.wasm.tar.gz::https://github.com/jmylchreest/rosec/releases/download/v0.2.5/rosec-provider-bitwarden-pm-0.2.5.wasm.tar.gz)
sha256sums=(109d0c0c65d6c52ede07c1f52bd82896c6a9763a5c1705b3836f2f5a97aabc9e)

package() {
  install -Dm644 "$srcdir/rosec_bitwarden_pm.wasm" "$pkgdir/usr/lib/rosec/providers/rosec_bitwarden_pm.wasm"
  install -Dm644 "$srcdir/rosec_bitwarden_pm.wasm.policy.toml" "$pkgdir/usr/lib/rosec/providers/rosec_bitwarden_pm.wasm.policy.toml"
  install -Dm644 "$srcdir/rosec_bitwarden_pm.wasm.minisig" "$pkgdir/usr/lib/rosec/providers/rosec_bitwarden_pm.wasm.minisig"
}

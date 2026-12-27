# Maintainer: Fredrik Storm <fredrik@fldc.se>
pkgname=nuphyctl-bin
pkgver=0.7.1
pkgrel=1
pkgdesc="Rust CLI for sending NuPhy keyboard HID commands"
arch=('x86_64' 'aarch64')
url="https://github.com/fldc/nuphyctl"
license=('MIT')
options=('!strip')
depends=('hidapi')
provides=('nuphyctl')
conflicts=('nuphyctl')
# Provenance verified for both archives and extracted executables.
# Source commit: 2abb7634a94caf5396a9f6112d5db7d61b884579
# Build: https://github.com/fldc/nuphyctl/actions/runs/52105465282
# Bundles and verification instructions: https://github.com/fldc/nuphyctl/releases/tag/v0.7.1
source_x86_64=(
    "$pkgname-$pkgver-linux-x86_64.tar.gz::https://github.com/fldc/nuphyctl/releases/download/v$pkgver/nuphyctl-v$pkgver-linux-x86_64.tar.gz"
)
source_aarch64=(
    "$pkgname-$pkgver-linux-aarch64.tar.gz::https://github.com/fldc/nuphyctl/releases/download/v$pkgver/nuphyctl-v$pkgver-linux-aarch64.tar.gz"
)

package() {
    install -Dm755 nuphyctl "$pkgdir/usr/bin/nuphyctl"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
    cp -R THIRD-PARTY-NOTICES "$pkgdir/usr/share/licenses/$pkgname/"
    install -Dm644 70-nuphyctl.rules "$pkgdir/usr/lib/udev/rules.d/70-nuphyctl.rules"
}
sha256sums_x86_64=('fa93e949db81016ec178ba5e10cfc60dcae99065826743cda58861ea8e567da3')
sha256sums_aarch64=('d321e43fb00e339b214dc41e9a3c78dec85749d42fb585bbc80bc86190ebe6ce')

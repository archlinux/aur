# Maintainer: Karlach-xd <zarieltiefling at protonmail dot com>

pkgname=ante-bin
pkgver=0.4.3
pkgrel=1
pkgdesc="Ante - A self-contained coding agent."
arch=('x86_64' 'aarch64')
url="https://ante.run"
license=('LicenseRef-ante-binary-preview')
depends=()
provides=('ante')
conflicts=('ante')
options=('!strip')

_baseurl="https://download.ante.run/releases/v${pkgver}"

source=("BINARY-TERMS.md")
source_x86_64=("ante-v${pkgver}-linux-x86_64-musl.tar.gz::${_baseurl}/ante-v${pkgver}-linux-x86_64-musl.tar.gz")
source_aarch64=("ante-v${pkgver}-linux-arm64-musl.tar.gz::${_baseurl}/ante-v${pkgver}-linux-arm64-musl.tar.gz")

sha256sums=('8704fc36dc5f6f29d1764aa26058c70452f9d75687bb815b0efe7cb01ce46dac')
sha256sums_x86_64=('939d0142a406fa0c24195af06572dfc0a1387d7652d47a0d91f2c88b9fd5d894')
sha256sums_aarch64=('df4e99e5fc4e616afc3d3e3baa2115a589d52fce23050cc71fb7fda9aac40bcd')

package() {
    install -Dm755 "$srcdir/ante" "$pkgdir/usr/lib/ante/ante"

    install -Dm755 /dev/stdin "$pkgdir/usr/bin/ante" <<'EOF'
#!/bin/sh
# Updates are handled by the package manager.
export ANTE_DISABLE_UPDATE=1
exec /usr/lib/ante/ante "$@"
EOF

    install -Dm644 "$srcdir/BINARY-TERMS.md" \
        "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}


# Maintainer: Karlach-xd <zarieltiefling at protonmail dot com>

pkgname=ante-bin
pkgver=0.4.2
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
sha256sums_x86_64=('2352e9d9903f28ebfe5142e4600e8e4c042d4a6f956715654a74af2d745a9989')
sha256sums_aarch64=('7e6a852a1e1de52a1cc9f812b9e8475a4072fd8ee006416216ee57af881f642a')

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


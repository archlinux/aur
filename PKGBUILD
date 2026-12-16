# Maintainer Chris Werner Rau <aur@cwrau.io>

_pkgname=codebase-memory-mcp
pkgbase=$_pkgname-bin
pkgname=($_pkgname-bin $_pkgname-ui-bin)
pkgver=0.13.0 # renovate: datasource=github-releases depName=DeusData/codebase-memory-mcp
pkgrel=1
pkgdesc="High-performance code intelligence MCP server with persistent knowledge graph"
url="https://github.com/DeusData/$_pkgname"
license=('MIT')
arch=('x86_64' 'aarch64')
source_x86_64=(
    "$_pkgname-$pkgver-portable-x86_64.tar.gz::$url/releases/download/v${pkgver}/$_pkgname-linux-amd64-portable.tar.gz"
    "$_pkgname-$pkgver-ui-portable-x86_64.tar.gz::$url/releases/download/v${pkgver}/$_pkgname-ui-linux-amd64-portable.tar.gz"
)
source_aarch64=(
    "$_pkgname-$pkgver-portable-aarch64.tar.gz::$url/releases/download/v${pkgver}/$_pkgname-linux-arm64-portable.tar.gz"
    "$_pkgname-$pkgver-ui-portable-aarch64.tar.gz::$url/releases/download/v${pkgver}/$_pkgname-ui-linux-arm64-portable.tar.gz"
)
sha512sums_x86_64=('fdd6b4a4fae7f211ce9b153aa436ced95f178343bc99b3d734a181c63951fb6d4c53b2cc92bd61327c6406d8158e962e35c07fa81d4cf5952e13727abf762d42'
                   'fdd6b4a4fae7f211ce9b153aa436ced95f178343bc99b3d734a181c63951fb6d4c53b2cc92bd61327c6406d8158e962e35c07fa81d4cf5952e13727abf762d42')
sha512sums_aarch64=('4af20653d547912e5f32e2ad6b4a9f1a057c66c84297fac3c01b055fdb539dcaf7c7726fd450d7f9c9c8445a2580d82033e8aa7da070a19adfb6fe9534c781a5'
                    '4af20653d547912e5f32e2ad6b4a9f1a057c66c84297fac3c01b055fdb539dcaf7c7726fd450d7f9c9c8445a2580d82033e8aa7da070a19adfb6fe9534c781a5')
noextract=(
    "$_pkgname-$pkgver-ui-portable-x86_64.tar.gz"
    "$_pkgname-$pkgver-ui-portable-aarch64.tar.gz"
)

prepare() {
    mkdir -p ui
    tar -xf "$_pkgname-$pkgver-ui-portable-$CARCH.tar.gz" -C ui
}

declare -A _pkgdescs _srcdirs
_pkgdescs=(
    [$_pkgname-bin]="$pkgdesc"
    [$_pkgname-ui-bin]="$pkgdesc (with UI)"
)
_srcdirs=(
    [$_pkgname-bin]=""
    [$_pkgname-ui-bin]="ui/"
)

for _pkg in "${pkgname[@]}"; do
    read -r -d '' pkgfun <<EOF
function package_${_pkg}() {
    pkgdesc="${_pkgdescs[$_pkg]}"
    provides=($_pkgname)
    conflicts=($_pkgname $_pkgname-git)

    install -D -m 0755 "\$srcdir/${_srcdirs[$_pkg]}$_pkgname" "\$pkgdir/usr/bin/$_pkgname"
}
EOF
    eval "$pkgfun"
done

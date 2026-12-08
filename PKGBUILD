# Maintainer Chris Werner Rau <aur@cwrau.io>

_pkgname=codebase-memory-mcp
pkgbase=$_pkgname-bin
pkgname=($_pkgname-bin $_pkgname-ui-bin)
pkgver=0.12.1 # renovate: datasource=github-releases depName=DeusData/codebase-memory-mcp
pkgrel=2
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
sha512sums_x86_64=('46ddc128d4c5726cce90141d4690bb3701e9298c6ae8402af1929f74a9dd5adfa7ec3d190a4df76cabc701679539e2f7f1a020aab1502c520bf06da8a2fc6826'
                   '46ddc128d4c5726cce90141d4690bb3701e9298c6ae8402af1929f74a9dd5adfa7ec3d190a4df76cabc701679539e2f7f1a020aab1502c520bf06da8a2fc6826')
sha512sums_aarch64=('c54522a31bf27e02676e2cb6a0e2723f257d29f82916c223cd219846d71d6c6273ae094db6fc01c591847beebf1949edf0dccb8769ae4785263c4e5553daab99'
                    'c54522a31bf27e02676e2cb6a0e2723f257d29f82916c223cd219846d71d6c6273ae094db6fc01c591847beebf1949edf0dccb8769ae4785263c4e5553daab99')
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

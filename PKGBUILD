# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=osgrep
pkgver=0.5.16
pkgrel=6
pkgdesc="Local grep-like semantic search tool for your codebase"
arch=('x86_64')
url="https://github.com/Ryandonofrio3/osgrep"
license=('Apache-2.0')
depends=('nodejs')
makedepends=('npm')
options=('!debug')
source=("https://registry.npmjs.org/$pkgname/-/$pkgname-$pkgver.tgz")
sha256sums=('576dcf371b4c09d45aaabe2e0ceb34ae9b66491394ad43bb23d1dace81aa5024')
noextract=("$pkgname-$pkgver.tgz")

latestver() {
    curl -s "https://registry.npmjs.org/$pkgname/latest" | jq -r '.version'
}

package() {
    npm install -g --prefix "$pkgdir/usr" "$srcdir/$pkgname-$pkgver.tgz"

    local node_modules="$pkgdir/usr/lib/node_modules"

    # npm installs optional native packages for the build host, but bundled
    # multi-platform prebuilds (usearch, simsimd) and musl builds ship anyway
    while IFS= read -r prebuilds; do
        find "$prebuilds" -mindepth 1 -maxdepth 1 ! -name 'linux-x64' -exec rm -rf {} +
    done < <(find "$node_modules" -type d -name prebuilds)
    find "$node_modules" -type f -name '*musl*' -delete

    # onnxruntime-node bundles binaries for every OS and architecture
    local onnx_bin="$pkgdir/usr/lib/node_modules/$pkgname/node_modules/onnxruntime-node/bin"
    find "$onnx_bin" -mindepth 2 -maxdepth 2 -type d ! -name linux -exec rm -rf {} +
    find "$onnx_bin" -mindepth 3 -maxdepth 3 -type d ! -name x64 -exec rm -rf {} +

    # Remove unnecessary files
    find "$pkgdir/usr" -type d -name .cache -exec rm -rf {} + 2>/dev/null || true

    # npm creates references to $pkgdir - remove them
    find "$pkgdir" -type f -name package.json -print0 | xargs -0 sed -i "/_where/d"

    # Fix permissions
    chown -R root:root "$pkgdir"
}

# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=githits
pkgver=0.44.0
pkgrel=1
pkgdesc="CLI and MCP server giving AI coding agents code context from open-source packages (GitHits)"
arch=('x86_64')
url="https://githits.com"
license=('Apache-2.0')
depends=('nodejs' 'glibc' 'libgcc')
makedepends=('npm')
optdepends=('gnome-keyring: Secret Service backend for storing OAuth credentials (or set GITHITS_AUTH_STORAGE=file)'
            'kwallet: Secret Service backend for storing OAuth credentials (or set GITHITS_AUTH_STORAGE=file)')
source=("$pkgname-$pkgver.tgz::https://registry.npmjs.org/githits/-/githits-$pkgver.tgz")
sha256sums=('3f01188b9b765e8f0c337a3b540c126a5562413f4cc6f6b6e42f3e667fd56866')
noextract=("$pkgname-$pkgver.tgz")

latestver() {
    curl -fsSL 'https://registry.npmjs.org/githits/latest' | python3 -c "import sys,json; print(json.load(sys.stdin)['version'])"
}

package() {
    # The registry tarball ships a prebuilt dist/ and a dev-only husky "prepare" hook,
    # so scripts are skipped. The only native code is the prebuilt @napi-rs/keyring
    # platform package, which npm resolves as an optional dependency for this arch.
    npm install -g --prefix "$pkgdir/usr" --cache "$srcdir/npm-cache" \
        --omit=dev --ignore-scripts "$srcdir/$pkgname-$pkgver.tgz"

    [[ -f "$pkgdir/usr/lib/node_modules/githits/node_modules/@napi-rs/keyring-linux-x64-gnu/keyring.linux-x64-gnu.node" ]] || {
        echo "keyring native binding missing" >&2
        return 1
    }
}

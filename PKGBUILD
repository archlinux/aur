# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=wirecat-tg-cli-bin
pkgver=0.148.5
pkgrel=1
pkgdesc='Personal-account Telegram CLI and MCP server for agents'
arch=('x86_64' 'aarch64')
url='https://wirecat.dev/en/docs/tg'
license=('Apache-2.0')
depends=('nodejs>=22.19.0' 'glibc' 'libgcc')
makedepends=('npm')
optdepends=('ffmpeg: audio and video conversion')
provides=("${pkgname%-bin}=$pkgver")
conflicts=("${pkgname%-bin}")
options=('!debug' '!strip')
source=("$pkgname-$pkgver.tgz::https://registry.npmjs.org/@wirecat/tg-cli/-/tg-cli-$pkgver.tgz"
        'wirecat-tg')
sha256sums=('27293fdb9bb9280b1c93653c8aaced82195a2ecb2db3ffed9928e3b8622cb11f'
            '2b43fca302985ce034b1be423cf1524297d272a29f2c401e9695577c7a0b94fb')

latestver() {
    curl -fsSL https://registry.npmjs.org/@wirecat/tg-cli/latest |
        python3 -c 'import json, sys; print(json.load(sys.stdin)["version"])'
}

noextract=("$pkgname-$pkgver.tgz")

prepare() {
    rm -rf "$srcdir/runtime"
    npm install -g --prefix "$srcdir/runtime" --omit=dev --ignore-scripts --no-audit --no-fund --engine-strict \
        "$srcdir/$pkgname-$pkgver.tgz"
}

check() {
    cd runtime/lib/node_modules/@wirecat/tg-cli
    # npm can silently omit the native optional packages for the target platform.
    node --input-type=module -e '
        import "@napi-rs/keyring"
        import { libraryFor, extensionFor } from "@wirecat/cli-core-sqlite"
        if (!libraryFor() || !extensionFor()) throw new Error("Missing SQLite or vector extension")
    '
    TG_NO_UPDATE_CHECK=1 node dist/bin/tg.js --version | grep -Fx "$pkgver"
}

package() {
    cd runtime/lib/node_modules/@wirecat/tg-cli
    local dest="$pkgdir/usr/lib/${pkgname%-bin}"
    install -d "$dest" "$pkgdir/usr/bin"
    cp -r --no-preserve=ownership . "$dest/"
    rm -rf "$dest/node_modules/.bin"
    find "$dest" -type f -exec chmod 644 {} +
    install -Dm755 "$srcdir/wirecat-tg" "$pkgdir/usr/bin/tg"
    ln -s tg "$pkgdir/usr/bin/wcat-tg"
    install -Dm644 THIRD_PARTY_NOTICES "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES"
}

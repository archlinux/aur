# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=wirecat-tg-cli
_pkgname=@wirecat/tg-cli
pkgver=0.149.13
pkgrel=1
pkgdesc='Personal-account Telegram CLI and MCP server for agents'
arch=('x86_64' 'aarch64')
url='https://wirecat.dev/en/docs/tg'
license=('Apache-2.0')
depends=('nodejs>=22.19.0' 'glibc' 'libgcc')
makedepends=('pnpm>=11' 'npm')
checkdepends=('git')
optdepends=('ffmpeg: audio and video conversion')
options=('!debug' '!strip')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/WireCatLabs/tg-cli/archive/refs/tags/v${pkgver}.tar.gz"
        'wirecat-tg')
sha256sums=('2adafdfd0afe02b29e33cda504ae441879be898fc1833af9947801851578c033'
            '2b43fca302985ce034b1be423cf1524297d272a29f2c401e9695577c7a0b94fb')

latestver() {
    curl -fsSL "https://registry.npmjs.org/${_pkgname}/latest" |
        python3 -c 'import json, sys; print(json.load(sys.stdin)["version"])'
}

# Use the packaged pnpm instead of downloading a second package-manager runtime.
_pnpm() {
    PNPM_CONFIG_MANAGE_PACKAGE_MANAGER_VERSIONS=false \
    PNPM_CONFIG_PACKAGE_MANAGER_STRICT=false pnpm "$@"
}

prepare() {
    cd "tg-cli-${pkgver}"
    _pnpm install --frozen-lockfile --ignore-scripts --config.engine-strict=true --store-dir "${srcdir}/pnpm-store"
}

build() {
    cd "tg-cli-${pkgver}"
    _pnpm run build
    npm pack --ignore-scripts --pack-destination "$srcdir"

    # The pnpm workspace overrides cli-core with its development build even after pruning.
    # Install our own tarball outside that workspace to resolve its release dependencies.
    cd "$srcdir"
    rm -rf "$srcdir/runtime"
    npm install -g --prefix "$srcdir/runtime" --omit=dev --ignore-scripts --no-audit --no-fund --engine-strict \
        "$srcdir/${pkgname}-${pkgver}.tgz"
}

check() {
    cd "tg-cli-${pkgver}"
    # Concurrent CLI subprocesses can exhaust the per-test deadline on busy builders.
    _pnpm test --no-file-parallelism

    cd "$srcdir/runtime/lib/node_modules/$_pkgname"
    # npm can silently omit the native optional packages for the target platform.
    node --input-type=module -e '
        import "@napi-rs/keyring"
        import { libraryFor, extensionFor } from "@wirecat/cli-core-sqlite"
        if (!libraryFor() || !extensionFor()) throw new Error("Missing SQLite or vector extension")
    '
    TG_NO_UPDATE_CHECK=1 node dist/bin/tg.js --version | grep -Fx "$pkgver"
}

package() {
    cd "tg-cli-${pkgver}"
    cd "$srcdir/runtime/lib/node_modules/$_pkgname"
    local dest="${pkgdir}/usr/lib/${pkgname}"
    install -d "$dest"
    cp -r --no-preserve=ownership . "$dest/"
    # Generated module labels retain the bundler's absolute build directory.
    find "$dest/dist" -type f -name '*.js' -exec \
        sed -i "s|^// common-js-names:${srcdir}/|// common-js-names:|" {} +

    rm -rf "$dest/node_modules/.bin"
    find "$dest" -type f -exec chmod 644 {} +
    install -d "${pkgdir}/usr/bin"
    install -Dm755 "${srcdir}/wirecat-tg" "${pkgdir}/usr/bin/tg"
    ln -s tg "${pkgdir}/usr/bin/wcat-tg"
    install -Dm644 THIRD_PARTY_NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES"
}

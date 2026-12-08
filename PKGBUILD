# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=wirecat-tg-cli
_pkgname=@wirecat/tg-cli
pkgver=0.144.11
pkgrel=1
pkgdesc='Personal-account Telegram CLI and MCP server for agents'
arch=('x86_64' 'aarch64')
url='https://wirecat.dev/en/docs/tg'
license=('Apache-2.0')
depends=('nodejs>=22.19.0' 'glibc' 'libgcc')
makedepends=('pnpm>=11' 'npm')
checkdepends=('git')
optdepends=('ffmpeg: audio and video conversion')
options=('!debug')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/WireCatLabs/tg-cli/archive/refs/tags/v${pkgver}.tar.gz"
        'wirecat-tg')
sha256sums=('5f92b03fb8e27b98b05a6051e53136e26a3526127116defe6991637742e32fbd'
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
}

check() {
    cd "tg-cli-${pkgver}"
    _pnpm test
}

package() {
    cd "tg-cli-${pkgver}"
    _pnpm prune --prod --ignore-scripts
    local dest="${pkgdir}/usr/lib/${pkgname}"
    install -d "$dest"
    bsdtar -xf "${srcdir}/${pkgname}-${pkgver}.tgz" -C "$dest" --strip-components=1
    cp -r --no-preserve=ownership node_modules "$dest/"
    # Generated module labels retain the bundler's absolute build directory.
    find "$dest/dist" -type f -name '*.js' -exec \
        sed -i "s|^// common-js-names:${srcdir}/|// common-js-names:|" {} +

    local platform
    case "$CARCH" in
        x86_64) platform=x64 ;;
        aarch64) platform=arm64 ;;
    esac
    local dir sqlite_dir
    for sqlite_dir in "$dest"/node_modules/.pnpm/@wirecat+cli-core-sqlite@*/node_modules/@wirecat/cli-core-sqlite; do
        [[ -d $sqlite_dir/lib ]] || continue
        for dir in "$sqlite_dir"/lib/*; do
            [[ ${dir##*/} == "linux-${platform}-gnu" ]] || rm -rf "$dir"
        done
    done
    for sqlite_dir in "$dest"/node_modules/.pnpm/@wirecat+cli-core-sqlite-*@*/node_modules/@wirecat/cli-core-sqlite-*; do
        [[ -e $sqlite_dir ]] || continue
        [[ ${sqlite_dir##*/} == "cli-core-sqlite-linux-${platform}-gnu" ]] || rm -rf "$sqlite_dir"
    done
    for dir in "$dest"/node_modules/.pnpm/@wirecat+cli-core-onnx@*/node_modules/@wirecat/cli-core-onnx/native/*; do
        [[ -d $dir && ${dir##*/} != "linux-${platform}" ]] && rm -rf "$dir"
    done
    rm -rf "$dest/node_modules/.bin"
    rm -f "$dest/node_modules/.modules.yaml" "$dest/node_modules/.pnpm-workspace-state-v1.json"
    find "$dest" -type f -exec chmod 644 {} +
    find "$dest" -type d -exec chmod 755 {} +
    find "$dest" -type f \( -name '*.node' -o -name '*.so*' \) -exec chmod 755 {} +
    install -d "${pkgdir}/usr/bin"
    install -Dm755 "${srcdir}/wirecat-tg" "${pkgdir}/usr/bin/tg"
    ln -s tg "${pkgdir}/usr/bin/wcat-tg"
    install -Dm644 THIRD_PARTY_NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICES"
}

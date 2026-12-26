# Maintainer: Yakov Till <yakov.till@gmail.com>
pkgname=flutterdec-bin
pkgver=0.1.0_alpha.6
pkgrel=1
pkgdesc='Static Flutter AOT decompiler — emits pseudo-Dart from libapp.so (ARM64)'
arch=('x86_64')
url='https://github.com/caverav/flutterdec'
license=('MIT')
provides=('flutterdec')
conflicts=('flutterdec')
optdepends=('python: reference snapshot producer for the Dart 3.12.1 record')
# The packaged registry pins the bundled Serwalker adapter by size and SHA-256, so
# makepkg must not rewrite it; only the CLI is stripped, in package().
options=('!strip' '!debug')

_tag="v${pkgver//_/-}"
source=("flutterdec-${pkgver}-Linux-X64.tar.gz::https://github.com/caverav/flutterdec/releases/download/${_tag}/flutterdec-${_tag}-Linux-X64.tar.gz"
        "LICENSE::https://raw.githubusercontent.com/caverav/flutterdec/${_tag}/LICENSE")
sha256sums=('65df251dac2e493adaa2ad3135c04ec5fd5e5dd14dfedda3d4c77bc9d8e93675'
            'ecbfc79ff871cb1044de5dadf508288fbfabe92d25670f4a176117c20889150d')

latestver() {
    gh api --paginate repos/caverav/flutterdec/releases --jq \
        '.[] | select(.draft == false) | .tag_name' |
        sed -nE 's/^v([0-9]+\.[0-9]+\.[0-9]+(-[a-zA-Z0-9.]+)?)$/\1/p' |
        sed 's/-/_/g' | sort -V | tail -1
}

check() {
    local _store="${srcdir}/adapter-store" _records _hash _installed=0
    local _expected="flutterdec ${pkgver//_/-}"

    [[ "$(bin/flutterdec --version)" == "$_expected" ]] ||
        { echo "error: binary reports '$(bin/flutterdec --version)', expected '${_expected}'" >&2; return 1; }

    # Every adapter the packaged registry authorizes must install from the
    # packaged bytes: a file that no longer matches its recorded size and SHA-256
    # is refused with store_artifact_digest_mismatch. A private store keeps the
    # host's own out of the result.
    rm -rf "$_store"
    _records="$(FLUTTERDEC_ADAPTER_STORE="$_store" FLUTTERDEC_SYMBOL_CACHE="$_store/symbols" \
        bin/flutterdec adapter list)"
    while read -r _hash; do
        FLUTTERDEC_ADAPTER_STORE="$_store" FLUTTERDEC_SYMBOL_CACHE="$_store/symbols" \
            bin/flutterdec adapter install --dart-hash "${_hash}" >/dev/null
        _installed=$((_installed + 1))
    done < <(printf '%s\n' "$_records" | sed -n 's/^hash=\([0-9a-f]\{32\}\) .*/\1/p')
    rm -rf "$_store"

    (( _installed > 0 )) || { echo "error: adapter list reported no records" >&2; return 1; }
}

package() {
    # The CLI resolves its registry, profiles and adapter as
    # <exe dir>/../share/flutterdec, so the release prefix is installed whole
    # under /usr/lib/flutterdec and /usr/bin/flutterdec links into it.
    install -Dm755 bin/flutterdec "${pkgdir}/usr/lib/flutterdec/bin/flutterdec"

    cp -r --no-preserve=ownership share "${pkgdir}/usr/lib/flutterdec/"
    find "${pkgdir}/usr/lib/flutterdec/share" -type d -exec chmod 755 {} +
    find "${pkgdir}/usr/lib/flutterdec/share" -type f -exec chmod 644 {} +
    chmod 755 "${pkgdir}/usr/lib/flutterdec/share/flutterdec/artifacts/flutterdec-serwalker"

    install -d "${pkgdir}/usr/bin"
    ln -s ../lib/flutterdec/bin/flutterdec "${pkgdir}/usr/bin/flutterdec"

    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

    strip --strip-unneeded "${pkgdir}/usr/lib/flutterdec/bin/flutterdec"
}

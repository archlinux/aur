# Maintainer: Manish Khadka <manish.khadka@tutanota.com>

pkgname=caveman-bin
_pkgname=caveman
pkgver=5.0.0
# Companion binary release the CLI pins (BINARY_RELEASE in the npm tarball).
# Usually equals pkgver; when upstream diverges, prepare() fails: set it literally.
_binver=$pkgver
pkgrel=1
pkgdesc='Make AI coding agents talk like a caveman, plus local context compression and metering (CLI + runtime binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/JuliusBrussee/caveman'
license=('Apache-2.0' 'MIT' 'BSD-2-Clause' 'BSD-3-Clause' 'OFL-1.1 OR GPL-2.0-or-later WITH Font-exception-2.0')
depends=('nodejs>=22.13')
optdepends=('chromium: headless browsing for caveman-browse')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
options=('!strip' '!debug')
noextract=("$_pkgname-$_binver-THIRD_PARTY_GO_LICENSES.tar.gz")

_rel="$url/releases/download/bin-v$_binver"
_bins=(caveman-proxy caveman-engine caveman-mcp cavemem caveman-browse caveman-shrink caveman-blocks)
_notices=(NOTICE.browse NOTICE.engine-pixel COPYRIGHT.musl LICENSE.zig SPLEEN_LICENSE.txt UNIFONT_LICENSE.txt)

source=("$_pkgname-$pkgver.tgz::https://registry.npmjs.org/@caveman-ai/cli/-/cli-$pkgver.tgz"
    "$_pkgname-$_binver-THIRD_PARTY_GO_LICENSES.tar.gz::$_rel/THIRD_PARTY_GO_LICENSES.tar.gz"
    "$_pkgname-$_binver-NOTICE.browse::$_rel/NOTICE.browse"
    "$_pkgname-$_binver-NOTICE.engine-pixel::$_rel/NOTICE.engine-pixel"
    "$_pkgname-$_binver-COPYRIGHT.musl::$_rel/COPYRIGHT.musl"
    "$_pkgname-$_binver-LICENSE.zig::$_rel/LICENSE.zig"
    "$_pkgname-$_binver-SPLEEN_LICENSE.txt::$_rel/SPLEEN_LICENSE.txt"
    "$_pkgname-$_binver-UNIFONT_LICENSE.txt::$_rel/UNIFONT_LICENSE.txt")
source_x86_64=("caveman-proxy-$_binver-x86_64::$_rel/caveman-proxy_linux_amd64"
    "caveman-engine-$_binver-x86_64::$_rel/caveman-engine_linux_amd64"
    "caveman-mcp-$_binver-x86_64::$_rel/caveman-mcp_linux_amd64"
    "cavemem-$_binver-x86_64::$_rel/cavemem_linux_amd64"
    "caveman-browse-$_binver-x86_64::$_rel/caveman-browse_linux_amd64"
    "caveman-shrink-$_binver-x86_64::$_rel/caveman-shrink_linux_amd64"
    "caveman-blocks-$_binver-x86_64::$_rel/caveman-blocks_linux_amd64")
source_aarch64=("caveman-proxy-$_binver-aarch64::$_rel/caveman-proxy_linux_arm64"
    "caveman-engine-$_binver-aarch64::$_rel/caveman-engine_linux_arm64"
    "caveman-mcp-$_binver-aarch64::$_rel/caveman-mcp_linux_arm64"
    "cavemem-$_binver-aarch64::$_rel/cavemem_linux_arm64"
    "caveman-browse-$_binver-aarch64::$_rel/caveman-browse_linux_arm64"
    "caveman-shrink-$_binver-aarch64::$_rel/caveman-shrink_linux_arm64"
    "caveman-blocks-$_binver-aarch64::$_rel/caveman-blocks_linux_arm64")
# Release binaries/notices: from upstream's signed checksums.txt (bin-v$_binver).
sha256sums=('cc4c67781ce3586d78eb920ff68d7a644f4e42f904e2657e6532cabad5e098af'
            'b87bf3736b79cdbe001c5aba83227a6320f18e3a3906329e0e1dd981402a2026'
            'ac8b226fb6e5d7ca20804794bf3da9c5bad3030191c312a89d6c55c0c14e104f'
            'bb4dec62bfc539d7f7edf66d4fac1edfb84eeb705733f8f63611e0aa87171378'
            'f9bc4423732350eb0b3f7ed7e91d530298476f8fec0c6c427a1c04ade22655af'
            '5c537d6853e005298a285d508cff9ac7192cea23576c840d485b2b586a7ff177'
            'f33fe8679d5b2abecc4f1313ce6c6bfa58262964de5f7bca146596a7318047af'
            '1e74cb82bf476843e97c2596297b04219b1a7e51f7238944a8c031cb9401fa87')
sha256sums_x86_64=('85df8d2c71026675233671d153a7cf6ea08e1aa7bc3659664f9d5702039c773f'
                   'f994e12024f83c8be1646748f8f5e545eb38c710c3b7b282f6bc9bc787c0f94b'
                   '0e9e0d07c0c876e1f5137df1b24e07dc82e8dac06f87c6d4594d6927de0b6314'
                   'e0c6c75e718c406ff2fe0b9b5bc35440d9ef251e351e50a6c9839d4a085312fd'
                   '74bb7afa9e56b7b4045c687c275b1285bb7e42cbfd5797e6330364fc8853ef15'
                   '8fffae0c75806c23b4201e4a8959d14b64a6a7bf4fe9c2817a64b550fb06f579'
                   'edb917309d776e5b12aa009334049da1ca8ea4de33679490df284e6f7682a006')
sha256sums_aarch64=('9f08041ada8640ba8bafacc9bbbf347c05789dce4b373e4a29618f83675d78e6'
                    'accaa7c73fc20ba66af4035526452a142c8af234fb6ecf1110901300b31b38bb'
                    'df95c986f355ad270e69754aa6fa8c7ebe763c1d256c7f390084ecbffadac460'
                    '5ef884ee887ba4f220d5211acb59bef8b06ade0c1721748acc348de8db44953e'
                    'b351bcd6dcc5f8575fd87a34228e0798cb62eb4976e71ae970d0f124881a7f39'
                    '2e60c257c2f3c887467bb42c3152be38b96d71df65f0f77e6ef8b6cf4a39380d'
                    '33b38b27e326fcee794c2dbba14883cd081e6e08c2dfd6ac9e0b491f7f4d292f')

prepare() {
    # The CLI downloads companions for exactly this tag; packaging any other
    # release would leave `caveman setup` reporting them as behind the pin.
    grep -q "BINARY_RELEASE = \"bin-v$_binver\"" package/dist/binaries.generated.js ||
        {
            error "CLI $pkgver does not pin bin-v$_binver; update _binver"
            return 1
        }
}

package() {
    # CLI: self-contained npm bundle (no runtime dependencies).
    local _lib="/usr/lib/node_modules/@caveman-ai/cli"
    install -d "$pkgdir$_lib" "$pkgdir/usr/bin"
    cp -r --no-preserve=ownership package/. "$pkgdir$_lib/"
    ln -s "$_lib/dist/index.js" "$pkgdir/usr/bin/$_pkgname"
    ln -s "$_lib/dist/index.js" "$pkgdir/usr/bin/cave"

    # Companions: on PATH, so the CLI uses them instead of downloading to ~/.caveman/bin.
    local _b
    for _b in "${_bins[@]}"; do
        install -Dm755 "$_b-$_binver-$CARCH" "$pkgdir/usr/bin/$_b"
    done

    local _lic="$pkgdir/usr/share/licenses/$pkgname"
    install -Dm644 -t "$_lic" package/LICENSE package/NOTICE
    local _n
    for _n in "${_notices[@]}"; do
        install -Dm644 "$_pkgname-$_binver-$_n" "$_lic/$_n"
    done
    install -d "$_lic/third-party-go"
    tar -xzf "$_pkgname-$_binver-THIRD_PARTY_GO_LICENSES.tar.gz" -C "$_lic/third-party-go" --no-same-owner
    find "$_lic/third-party-go" -type d -exec chmod 755 {} + -o -type f -exec chmod 644 {} +
    install -Dm644 package/README.md "$pkgdir/usr/share/doc/$_pkgname/README.md"
}

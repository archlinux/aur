# Maintainer: Manish Khadka <manish.khadka@tutanota.com>
# Keywords: ai-agents claude-code token-compression llm

pkgname=caveman-bin
_pkgname=caveman
pkgver=5.1.0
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
sha256sums=('e94c16496097aa0b7c0f29108e2f237eee72f99a1a928ed3c5541b408fe5e70b'
            'b87bf3736b79cdbe001c5aba83227a6320f18e3a3906329e0e1dd981402a2026'
            'ac8b226fb6e5d7ca20804794bf3da9c5bad3030191c312a89d6c55c0c14e104f'
            'bb4dec62bfc539d7f7edf66d4fac1edfb84eeb705733f8f63611e0aa87171378'
            'f9bc4423732350eb0b3f7ed7e91d530298476f8fec0c6c427a1c04ade22655af'
            '5c537d6853e005298a285d508cff9ac7192cea23576c840d485b2b586a7ff177'
            'f33fe8679d5b2abecc4f1313ce6c6bfa58262964de5f7bca146596a7318047af'
            '1e74cb82bf476843e97c2596297b04219b1a7e51f7238944a8c031cb9401fa87')
sha256sums_x86_64=('8176ea35e26813eb6aa5c4aa3e1dc7c0e1f408da68db937ea48a09bb33b43b53'
                   '40e8649e16bd1dce56e6aa9e5b41eadbd7ddd50b754c37eaf13e9943c2693c11'
                   '281f753e9f1e05997306e3a2d3a89a7c598f740c7f25436658a6b7be04ed1fcd'
                   'ef8c2062ac561b65c6c20caa563a6ae97e2440ceec16fb2a23f1e58e0b5743e1'
                   '469529f8594c4fa27890cf5c201a560a0513a385a4b5e56de3962018525c818f'
                   'ffbd5149ca72aa5ef8169c9b7707699205146864accbd581e3d8ae9908d19ea1'
                   'edb917309d776e5b12aa009334049da1ca8ea4de33679490df284e6f7682a006')
sha256sums_aarch64=('768f154f98c4a57c249788e3c4899069f4e763c87be2704b20099ba592227650'
                    '7d2d97410a8e075719ead05725afc804d51647dc52ca5ffd52cffc2109263d8d'
                    'f9668ca40c52720ae0d8ff0be228b0442683bf8be3cc74267f54f96aa60a3534'
                    '6c552901c4887453311d9dd8b166ef13233ff472d40c817d5b62ed7fdb09fa79'
                    '1cfac94c35919d035e0eb04083f1853422241fddfd05918c0637aa7be45e17b8'
                    '5413fadf83a624eebb8b9f5157c1456efc3729f4c6f0b8173aa0ddf27e0d5cd7'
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

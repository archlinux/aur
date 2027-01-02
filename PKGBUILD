# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=opencode-browse-bin
pkgver=0.5.5
pkgrel=1
pkgdesc="Let your AI agents use your real browser (native MCP server and CLI)"
arch=('x86_64' 'aarch64')
url="https://opencode.ai/product/browse"
license=('MIT')
depends=('glibc')
provides=('opencode-browse')
conflicts=('opencode-browse')
optdepends=('xdg-utils: open the extension page from `browse install`')
options=('!strip' '!debug')
install="$pkgname.install"

# Upstream publishes the CLI only as npm platform packages; its GitHub releases carry the extension
# zip, the npm launcher and checksums, no standalone binary.
source_x86_64=("${pkgname%-bin}-x86_64-${pkgver}.tgz::https://registry.npmjs.org/@opencode/browse-linux-x64/-/browse-linux-x64-${pkgver}.tgz")
sha256sums_x86_64=('398a38457c38f824e7f07e9b01ff56737b57757d1014c1556e79f9dc6fe99adc')
sha256sums_aarch64=('5df6024b006afc5a51d99f35a2c04ce0317e5e71754e9aca197d9b108928716c')
source_aarch64=("${pkgname%-bin}-aarch64-${pkgver}.tgz::https://registry.npmjs.org/@opencode/browse-linux-arm64/-/browse-linux-arm64-${pkgver}.tgz")

latestver() {
  curl -fsSL https://registry.npmjs.org/@opencode/browse |
    python3 -c 'import sys, json; print(json.load(sys.stdin)["dist-tags"]["latest"])'
}

package() {
  install -Dm755 "${srcdir}/package/bin/browse" "${pkgdir}/usr/bin/browse"

  # the npm package also exposes the launcher under these two names, which agent configs written
  # against it name; the binary takes the same arguments either way.
  ln -s browse "${pkgdir}/usr/bin/opencode-browser"
  ln -s browse "${pkgdir}/usr/bin/opencode-browser-cli"

  install -Dm644 "${srcdir}/package/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

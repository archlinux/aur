# Maintainer: LIghtJUNction (https://github.com/LIghtJUNction)
pkgname=ssmcp-bin
pkgver=0.30.13
pkgrel=1
pkgdesc='Mount and forward local MCP services over HTTPS (official binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/LIghtJUNction/ssmcp'
license=('MIT' 'Apache-2.0')
depends=('glibc' 'libgcc_s.so')
optdepends=('systemd: system and user service management'
            'polkit: system service and configuration authorization in Omarchy'
            'fuse3: native MCP filesystem mounting'
            'bash: MCP filesystem tool wrappers')
provides=("ssmcp=$pkgver")
conflicts=('ssmcp' 'ssmcp-git')
options=('!strip' '!debug')
source_x86_64=("ssmcp-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/ssmcp-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("ssmcp-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/ssmcp-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('5a91d79bb4c412ee09839b8f0e0edf740f3984cb7a25fdff5618c1aa8b3c1402')
sha256sums_aarch64=('66e553d1eca69b555f39931844a2385584d723aa2f45999364d220ff7a9ffcdc')

# The tagged 0.30.1 editor referenced a removed completion table.
if [[ $pkgver == 0.30.1 ]]; then
  source+=("ConfigSyntax-$pkgver.js::https://raw.githubusercontent.com/LIghtJUNction/ssmcp/03dc6df17b7a83a33e8527cea71359d8584230a8/packaging/omarchy/ConfigSyntax.js")
  sha256sums+=('bdf1b74bfa5abf00f34c22ecc1176840cfba4a60326af0aaf107203998a36848')
fi

package() {
  local scope template
  install -Dm755 "$srcdir/ssmcp" "$pkgdir/usr/bin/ssmcp"
  install -Dm755 "$srcdir/ssmcpd" "$pkgdir/usr/bin/ssmcpd"
  install -Dm644 "$srcdir/packaging/systemd/ssmcpd.service" "$pkgdir/usr/lib/systemd/system/ssmcpd.service"
  install -Dm644 "$srcdir/packaging/systemd/system/ssmcp.service" "$pkgdir/usr/lib/systemd/system/ssmcp.service"
  install -Dm644 "$srcdir/packaging/systemd/user/ssmcp.service" "$pkgdir/usr/lib/systemd/user/ssmcp.service"
  for scope in system user; do
    template="$srcdir/packaging/systemd/$scope/ssmcp@.service"
    if [[ -f "$template" ]]; then
      install -Dm644 "$template" "$pkgdir/usr/lib/systemd/$scope/ssmcp@.service"
    fi
  done
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy" "$srcdir"/packaging/omarchy/*.{qml,js,json}
  if [[ $pkgver == 0.30.1 ]]; then
    install -Dm644 "$srcdir/ConfigSyntax-$pkgver.js" "$pkgdir/usr/share/ssmcp/omarchy/ConfigSyntax.js"
  fi
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy/i18n" "$srcdir"/packaging/omarchy/i18n/*.json
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/mcpfs" "$srcdir/vendor/mcpfs/LICENSE" "$srcdir/vendor/mcpfs/NOTICE" "$srcdir/vendor/mcpfs/README.ssmcp.md"
  install -Dm644 -t "$pkgdir/usr/share/doc/ssmcp" "$srcdir/README.md" "$srcdir/README.zh-CN.md"
}

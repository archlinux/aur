# Maintainer: LIghtJUNction (https://github.com/LIghtJUNction)
pkgname=ssmcp-bin
pkgver=0.20.2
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
sha256sums_x86_64=('09422d1ce5088377180508fdf3e8c0c1c72ba736d443248f360b5df7d1388f60')
sha256sums_aarch64=('c0a95be8f89333cc375b009e88d37d957e845d12100ea6d6a5070f31b04b5754')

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
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy/i18n" "$srcdir"/packaging/omarchy/i18n/*.json
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/mcpfs" "$srcdir/vendor/mcpfs/LICENSE" "$srcdir/vendor/mcpfs/NOTICE" "$srcdir/vendor/mcpfs/README.ssmcp.md"
  install -Dm644 -t "$pkgdir/usr/share/doc/ssmcp" "$srcdir/README.md" "$srcdir/README.zh-CN.md"
}

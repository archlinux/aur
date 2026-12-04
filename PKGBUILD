# Maintainer: LIghtJUNction (https://github.com/LIghtJUNction)
pkgname=ssmcp-bin
pkgver=0.12.7
pkgrel=1
pkgdesc='Mount and forward local MCP services over HTTPS (official binaries)'
arch=('x86_64' 'aarch64')
url='https://github.com/LIghtJUNction/ssmcp'
license=('MIT')
depends=('glibc' 'libgcc_s.so')
optdepends=('systemd: system and user service management'
            'polkit: system service and configuration authorization in Omarchy')
provides=("ssmcp=$pkgver")
conflicts=('ssmcp' 'ssmcp-git')
options=('!strip' '!debug')
source_x86_64=("ssmcp-$pkgver-x86_64.tar.gz::$url/releases/download/v$pkgver/ssmcp-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("ssmcp-$pkgver-aarch64.tar.gz::$url/releases/download/v$pkgver/ssmcp-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('870b5bfa4feb3465b45a1b5454f0fe811b722bd75f54c63554d55f56caf8e217')
sha256sums_aarch64=('459f05f72b56444a92c4668ca903dcbeac51b701694b064d38829a1f578a76b1')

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
  install -Dm644 -t "$pkgdir/usr/share/doc/ssmcp" "$srcdir/README.md" "$srcdir/README.zh-CN.md"
}

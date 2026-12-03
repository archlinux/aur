# Maintainer: LIghtJUNction (https://github.com/LIghtJUNction)
pkgname=ssmcp-bin
pkgver=0.12.4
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
sha256sums_x86_64=('66c51de1f4e838162e9e508b3c7f93b7485233ac1a93b8c08410f7ef9c7982fc')
sha256sums_aarch64=('9e8d8047c00456aaf725c233b5acea7deec6f9894ce67bff2312baad056e142e')

package() {
  install -Dm755 "$srcdir/ssmcp" "$pkgdir/usr/bin/ssmcp"
  install -Dm755 "$srcdir/ssmcpd" "$pkgdir/usr/bin/ssmcpd"
  install -Dm644 "$srcdir/packaging/systemd/ssmcpd.service" "$pkgdir/usr/lib/systemd/system/ssmcpd.service"
  install -Dm644 "$srcdir/packaging/systemd/system/ssmcp.service" "$pkgdir/usr/lib/systemd/system/ssmcp.service"
  install -Dm644 "$srcdir/packaging/systemd/user/ssmcp.service" "$pkgdir/usr/lib/systemd/user/ssmcp.service"
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy" "$srcdir"/packaging/omarchy/*.{qml,js,json}
  install -Dm644 -t "$pkgdir/usr/share/ssmcp/omarchy/i18n" "$srcdir"/packaging/omarchy/i18n/*.json
  install -Dm644 "$srcdir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 -t "$pkgdir/usr/share/doc/ssmcp" "$srcdir/README.md" "$srcdir/README.zh-CN.md"
}

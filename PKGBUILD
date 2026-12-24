# Maintainer: LIghtJUNction (https://github.com/LIghtJUNction)
pkgname=ssmcp-bin
pkgver=0.30.16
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
sha256sums_x86_64=('f7dbd3796c295cc2b27624cfcc9aa060bf47b832c1bf72dabdf53c3eff812fdd')
sha256sums_aarch64=('0954c2914ad01b950edcb6724f25b391004a3f953973bf86079b656e0d6a6bc5')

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

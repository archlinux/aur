# Maintainer: PowerShell Token Killer contributors
pkgname=ptk-bin
pkgver=0.3.0rc7
pkgrel=1
pkgdesc='Warm PowerShell MCP sessions with compact, recoverable output'
arch=('x86_64' 'aarch64')
url='https://github.com/AlsoBeltrix/PowerShell-Token-Killer'
license=('Apache-2.0')
depends=('gcc-libs' 'glibc' 'icu' 'openssl' 'krb5' 'zlib' 'rtk')
provides=('ptk')
conflicts=('ptk')
options=('!strip' '!debug')
source_x86_64=('ptk-0.3.0-rc.7-linux-x64.tar.gz::https://github.com/AlsoBeltrix/PowerShell-Token-Killer/releases/download/v0.3.0-rc.7/ptk-0.3.0-rc.7-linux-x64.tar.gz')
sha256sums_x86_64=('9861216e103f65fc9f24aa1179c475468aba55b16e456819410078bf3d0855a2')
source_aarch64=('ptk-0.3.0-rc.7-linux-arm64.tar.gz::https://github.com/AlsoBeltrix/PowerShell-Token-Killer/releases/download/v0.3.0-rc.7/ptk-0.3.0-rc.7-linux-arm64.tar.gz')
sha256sums_aarch64=('ae9acbfeed31a857994d37e83cf4ed5f3f6625b105d207c828636cc9c371e227')

package() {
  install -d "$pkgdir/usr/lib/ptk" "$pkgdir/usr/bin"
  cp -a "$srcdir/bin" "$srcdir/scripts" "$srcdir/src" "$pkgdir/usr/lib/ptk/"
  install -m644 "$srcdir/VERSION" "$srcdir/BUILD-PROVENANCE.json" "$srcdir/LICENSE" "$srcdir/README.md" "$pkgdir/usr/lib/ptk/"
  ln -s /usr/lib/ptk/bin/ptk "$pkgdir/usr/bin/ptk"
}

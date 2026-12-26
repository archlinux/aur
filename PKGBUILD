# Maintainer: jandrus <jlandrus@protonmail.com>
pkgname=seebeck-monitor-bin
pkgver=0.2.2
pkgrel=1
pkgdesc="Seebeck central hardware fleet monitor, embedded Web UI, Telegram and email alerts & MCP server (prebuilt)"
arch=('x86_64' 'aarch64')
url="https://github.com/jandrus/seebeck"
license=('AGPL-3.0-only')
depends=('glibc')
provides=('seebeck-monitor')
conflicts=('seebeck-monitor')
backup=('etc/seebeck/monitor.toml')
install=seebeck-monitor.install
source_x86_64=("${url}/releases/download/v${pkgver}/seebeck-monitor-${pkgver}-x86_64-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/v${pkgver}/seebeck-monitor-${pkgver}-aarch64-linux-gnu.tar.gz")
sha256sums_x86_64=('2947572a46d6e716dfcf58fa8e2e8e96112753ad512097a1982108b64db9dc27')
sha256sums_aarch64=('5c07030cefc0e3a3b9009a3d61cd662ec58a1d4e66ab53949a86b0d9b5713911')

package() {
  install -Dm755 seebeck "${pkgdir}/usr/bin/seebeck"
  install -Dm644 monitor.toml "${pkgdir}/etc/seebeck/monitor.toml"
  install -Dm644 seebeck-monitor.service "${pkgdir}/usr/lib/systemd/system/seebeck-monitor.service"
  install -Dm644 seebeck-monitor.conf "${pkgdir}/usr/lib/sysusers.d/seebeck-monitor.conf"
  install -Dm644 seebeck.conf "${pkgdir}/usr/lib/tmpfiles.d/seebeck.conf"
  install -Dm644 SKILL.md "${pkgdir}/usr/share/seebeck/SKILL.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
  install -Dm644 THIRD-PARTY-NOTICES "${pkgdir}/usr/share/licenses/${pkgname}/THIRD-PARTY-NOTICES"
}

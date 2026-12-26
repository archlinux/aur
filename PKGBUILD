# Maintainer: jandrus <jlandrus@protonmail.com>
pkgname=seebeck-monitor-bin
pkgver=0.2.1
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
sha256sums_x86_64=('9a5809020a533b37cdc56ba5a10c1df619e47c4935474bd0de8e75ca6cb9a096')
sha256sums_aarch64=('2d7a29149888e4362da4216309e2305d262103138928f1122b94e5fd53446767')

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

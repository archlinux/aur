# Maintainer: Twilight0 <twilight0@vivaldi.net>

pkgname=muse-code-bin
_pkgname=muse
_realver="1.4.28-R10562.1"
pkgver=1.4.28.r10562.1
pkgrel=1
pkgdesc="Terminal-based AI coding agent powered by Meta's Muse Spark (dev.meta.ai)"
arch=('x86_64' 'aarch64')
url="https://dev.meta.ai"
license=('custom:Meta Model API Terms of Service')
depends=('ca-certificates' 'python')
optdepends=(
  'git: for workspace worktree isolation and version control operations'
  'qemu-user: optional AVX2 emulation fallback (only used with MUSE_QEMU=1 or --qemu)'
)
provides=('muse-code' 'musecode' 'muse-bin' 'musecode-bin')
conflicts=('muse-bin' 'musecode-bin' 'musecode')
options=('!strip')

source=('muse.sh' 'muse-session' 'muse-mcp' 'muse-stats')
source_x86_64=("${pkgname}-${pkgver}-x86_64::https://lookaside.facebook.com/lookaside/muse/download/?channel=muse&version=${_realver}&file=muse-x86-linux")
source_aarch64=("${pkgname}-${pkgver}-aarch64::https://lookaside.facebook.com/lookaside/muse/download/?channel=muse&version=${_realver}&file=muse-aarch64-linux")

sha256sums=('596efb580ea11892824063c79d8d6dae49af5c655e8f0d388c5683af50c9989e' 'a1fe34c465c57feccf4bc4eeb992f96827815a475d840753a8f0a974ddae2f94' '4de84ac87ab129d081a064c11f2d55226c9c1ae478897cd02b17c0c28adbf7c0' 'e1b73add774113722e0452c860f83bc4ec3e8d5189897c302cd8856a681fa050')
sha256sums_x86_64=('987080744b3928c3dd9b6ad1165632991b089c044609af7daec1efcd303d4202')
sha256sums_aarch64=('393b3b966506ea0d6576ac3e7dc0327873d1c1fb2845561033061a631b708246')

package() {
  install -Dm755 "${srcdir}/${pkgname}-${pkgver}-${CARCH}" "${pkgdir}/usr/lib/muse/muse"
  install -Dm755 "${srcdir}/muse.sh" "${pkgdir}/usr/bin/muse"
  install -Dm755 "${srcdir}/muse-session" "${pkgdir}/usr/lib/muse/muse-session"
  install -Dm755 "${srcdir}/muse-mcp" "${pkgdir}/usr/lib/muse/muse-mcp"
  install -Dm755 "${srcdir}/muse-stats" "${pkgdir}/usr/lib/muse/muse-stats"
  ln -s muse "${pkgdir}/usr/bin/muse-code"
  ln -s /usr/lib/muse/muse-session "${pkgdir}/usr/bin/muse-session"
  ln -s /usr/lib/muse/muse-mcp "${pkgdir}/usr/bin/muse-mcp"
  ln -s /usr/lib/muse/muse-stats "${pkgdir}/usr/bin/muse-stats"
}

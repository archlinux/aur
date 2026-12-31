# Maintainer: ks1686 <ks1686@users.noreply.github.com>
# Made by release/pack.sh in https://gitlab.peapod.fyi/ks1686/shards; change it there.
pkgname=shards-ai-bin
pkgver=0.2.0
pkgrel=1
pkgdesc='One program for everything you do with AI models, on your own machines'
arch=('x86_64' 'aarch64')
url='https://gitlab.peapod.fyi/ks1686/shards'
# The program holds parts of Bend and the GNU C Library.
license=('MIT' 'Apache-2.0' 'LGPL-2.1-or-later')
depends=('bash' 'bubblewrap' 'curl' 'git')
provides=('shards-ai')
# The package manager of Crystal has a command of the same name.
conflicts=('shards-ai' 'shards')
options=('!strip' '!debug')
source=("shards-ai-${pkgver}-LICENSES::${url}/-/releases/v${pkgver}/downloads/LICENSES")
sha256sums=('e3c1f65bff82de98d88bfc9473f302763022605185e784878c55b9fc5df14064')
source_x86_64=("shards-ai-${pkgver}-x86_64.gz::${url}/-/releases/v${pkgver}/downloads/shards-linux-x64.gz")
sha256sums_x86_64=('2e3b5f4d86e54bc718d9055fec7dbec5105d4583090a3928ed0fbf635681fc0a')
source_aarch64=("shards-ai-${pkgver}-aarch64.gz::${url}/-/releases/v${pkgver}/downloads/shards-linux-arm64.gz")
sha256sums_aarch64=('c18ad0ae1e4cbf83f8511b725f7854d28ffd5deae493ec285f98a5829aeadcfd')

package() {
  install -Dm755 "shards-ai-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/shards"
  install -Dm644 "shards-ai-${pkgver}-LICENSES" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES"
}

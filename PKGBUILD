# Maintainer: ks1686 <ks1686@users.noreply.github.com>
# Made by release/pack.sh in https://gitlab.peapod.fyi/ks1686/shards; change it there.
pkgname=shards-ai-bin
pkgver=0.1.0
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
sha256sums=('eb8194eb087dbe53ffcb06ca718495ec971358a196f4b46dcd145d161d313b24')
source_x86_64=("shards-ai-${pkgver}-x86_64.gz::${url}/-/releases/v${pkgver}/downloads/shards-linux-x64.gz")
sha256sums_x86_64=('f874402dde0cb35ac24e31ddb50667d72f8a6597c8ee6f916610e47fdaee5d92')
source_aarch64=("shards-ai-${pkgver}-aarch64.gz::${url}/-/releases/v${pkgver}/downloads/shards-linux-arm64.gz")
sha256sums_aarch64=('5fc3f022fe71586e1dfb7ab1d4c798a73d03c6a05b0459042220b9d176286681')

package() {
  install -Dm755 "shards-ai-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/shards"
  install -Dm644 "shards-ai-${pkgver}-LICENSES" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSES"
}

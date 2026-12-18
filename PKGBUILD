# Maintainer: Yakov Till <yakov.till@gmail.com>

pkgname=pi-ext-bash-diff
pkgver=0.1.1
pkgrel=1
pkgdesc='Diff of what each Bash command actually changed, for the Pi coding agent'
arch=('any')
url='https://github.com/lruijsink/pi-bash-diff'
license=('MIT')
# The extension snapshots the work tree with git before and after every bash call.
depends=('git')
install="${pkgname}.install"

_pi_pkgroot=/usr/share/pi/extensions
_piname=pi-bash-diff
_npmname=pi-bash-diff

source=("${_npmname}-${pkgver}.tgz::https://registry.npmjs.org/${_npmname}/-/${_npmname}-${pkgver}.tgz")
sha256sums=('7a0043923336acff2c29e630429c2fb3c5ade5d0884d5ef38a68b9f8ec7b9347')

latestver() {
  curl -fsSL "https://registry.npmjs.org/${_npmname}/latest" | jq -r '.version'
}

package() {
  # Nothing to resolve: the extension imports only the host packages and node
  # builtins. If upstream ever adds a runtime dependency the tarball alone would
  # stop working, so that is a build error rather than a broken install.
  if jq -e '(.dependencies // {}) | length > 0' "${srcdir}/package/package.json" >/dev/null; then
    error "upstream now declares runtime dependencies; resolve them with npm and prune the tree to the declared closure"
    return 1
  fi
  install -dm755 "${pkgdir}${_pi_pkgroot}"
  cp -a --no-preserve=ownership "${srcdir}/package" "${pkgdir}${_pi_pkgroot}/${_piname}"
  install -Dm644 "${srcdir}/package/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

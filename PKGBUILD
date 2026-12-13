# Maintainer: Rubin Simons <me@rubin55.org>
# Contributor: Daniel M. Capella <polyzen@archlinux.org>
# Contributor: hexchain <i at hexchain dot org>

_branch=main
_pkgname=yaml-language-server
pkgname=${_pkgname}-git
pkgver=2.0.0.r15.g2c00ba1d
pkgrel=1
pkgdesc='YAML Language Server, git main build'
url="https://github.com/redhat-developer/${_pkgname}"
license=(MIT)
arch=(any)
conflicts=(yaml-language-server)
provides=("${_pkgname}=${pkgver}")
depends=(nodejs)
makedepends=(jq yarn)
source=("${pkgname}::git+${url}.git#branch=${_branch}")
sha256sums=('SKIP')

pkgver() {
	cd "${srcdir}/${pkgname}"
	# Upstream has stray tags (untagged-*, list), so match numeric only
	git describe --long --tags --match '[0-9]*' | sed 's/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd $pkgname
  yarn --frozen-lockfile
  yarn compile
}

check() {
  cd $pkgname
  # see: https://github.com/redhat-developer/yaml-language-server/issues/1018
  yarn test
}

package() {
  cd $pkgname

  # Emulate `npm prune --omit=dev`
  cp package.json{,.bak}
  read -ra devDependencies < <(jq -r '.devDependencies | keys | join(" ")' package.json)
  yarn install
  yarn remove --frozen-lockfile "${devDependencies[@]}"
  mv package.json{.bak,}

  install -d "$pkgdir"/usr/{bin,lib/node_modules/$_pkgname}
  ln -s ../lib/node_modules/$_pkgname/bin/$_pkgname "$pkgdir"/usr/bin/$_pkgname
  cp -r bin l10n node_modules out package.json "$pkgdir"/usr/lib/node_modules/$_pkgname
  install -Dm644 -t "$pkgdir"/usr/share/doc/$pkgname {CHANGELOG,README}.md
  install -Dm644 -t "$pkgdir"/usr/share/licenses/$pkgname LICENSE
}

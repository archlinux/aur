# Maintainer: JohnChiao <johnchiao@outlook.com>

pkgname=cherry-pack-git
pkgver=0.1.0
pkgrel=1
pkgdesc="Manage Arch Linux packages like cherry-pick"
arch=('any')
url="https://github.com/JohnChiao75/cherry-pack"
license=('MIT')
depends=('pacman' 'python')
optdepends=('yay: AUR package support')
makedepends=('git')
source=("${pkgname}::git+${url}.git#branch=main")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${pkgname}"
  if tag=$(git describe --long --tags 2>/dev/null); then
    printf '%s' "${tag#v}" | sed -E 's/([^-]*-g)/r\1/; s/-/./g'
  else
    printf '0.1.0.r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  fi
}

package() {
  cd "${srcdir}/${pkgname}"
  install -Dm755 cherry-pack "${pkgdir}/usr/bin/cherry-pack"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# Maintainer: Felipe BF <fprgw32 at gmail dot com>

_name=asciichart-cpp
pkgname="${_name}-git"
pkgver=0.1.0.r30.7464831
pkgrel=1
pkgdesc="Nice-looking lightweight console ASCII line charts, using C++, no dependencies."
url="https://github.com/Civitasv/asciichart"
arch=('any')
license=('MIT')
makedepends=('git')
conflicts=("${_name}")

source=("${_name}::git+${url}.git#branch=master")
sha256sums=('SKIP')

pkgver() {
  cd "${srcdir}/${_name}"

  if [[ -f VERSION ]]; then
    printf "%s.r%s.%s" "$(tr -d '[:space:]' < VERSION)" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  else
    printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
  fi
}

package() {
  cd "${srcdir}/${_name}"

  install -dm755 "${pkgdir}/usr/include/ascii"

  for f in include/ascii/*; do
    install -Dm644 "$f" -t "${pkgdir}/usr/include/ascii"
  done

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}


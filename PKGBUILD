# Maintainer: levinion <https://github.com/levinion>
pkgname=stor-git
pkgver=r0.0000000
pkgrel=1
pkgdesc="A simpler GNU Stow alternative in Rust (development version)"
arch=('x86_64' 'aarch64')
url='https://github.com/levinion/stor'
license=('GPL-3.0-only')
provides=('stor')
conflicts=('stor')
makedepends=('cargo' 'git')
source=("git+https://github.com/levinion/stor.git")
sha256sums=('SKIP')

pkgver() {
  local dir="${srcdir:-.}/stor"
  if [[ ! -d "$dir/.git" ]]; then
    printf 'r0.0000000'
    return
  fi
  cd "$dir"
  if git describe --long --tags >/dev/null 2>&1; then
    git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
  else
    printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
  fi
}

build() {
  cd "${srcdir}/stor"
  cargo build --release --locked
}

package() {
  install -Dm755 "${srcdir}/stor/target/release/stor" "${pkgdir}/usr/bin/stor"
  install -Dm644 "${srcdir}/stor/completions/zsh/_stor" \
    "${pkgdir}/usr/share/zsh/site-functions/_stor"
  install -Dm644 "${srcdir}/stor/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

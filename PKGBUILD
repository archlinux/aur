# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: clove3am (aka: Caltlgin) <clove.dev.mailbox.org>
# Contributor: Wenxuan <wenxuangm@gmail.com>

_name='csview'
pkgname="${_name}-git"
pkgver=1.3.4.r30.gcb2178a
pkgrel=2
pkgdesc='Pretty and fast csv viewer for cli with cjk/emoji support (development version)'
arch=('x86_64')
url='https://github.com/wfxr/csview'
license=('MIT OR Apache-2.0')
provides=("${_name}")
conflicts=("${_name}")
depends=(
  'gcc-libs'
  'glibc'
)
makedepends=(
  'cargo'
  'git'
)

source=("${pkgname}::git+${url}")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname}"
  git describe --long --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${pkgname}"
  cargo fetch --locked --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
  cd "${pkgname}"
  cargo build --release --frozen
}

package() {
  cd "${pkgname}"
  install -Dm755 "target/release/${_name}" -t "${pkgdir}/usr/bin"
  install -Dm644 "completions/bash/${_name}.bash" "${pkgdir}/usr/share/bash-completion/completions/${_name}"
  install -Dm644 "completions/fish/${_name}.fish" -t "${pkgdir}/usr/share/fish/vendor_completions.d"
  install -Dm644 "completions/zsh/_${_name}" -t "${pkgdir}/usr/share/zsh/site-functions"
  install -Dm644 "README.md" -t "${pkgdir}/usr/share/doc/${_name}"
  install -Dm644 "LICENSE-MIT" -t "${pkgdir}/usr/share/licenses/${pkgname}"
  install -Dm644 "LICENSE-APACHE" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}


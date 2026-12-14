# Maintainer: Felipe BF <fprgw32 at gmail dot com>
# Contributor: Christian Hesse <mail@eworm.de>
# Contributor: sebikul <sebikul@gmail.com>
# Contributor: Gergely Tamas <dice@mfa.kfki.hu>

_name=afio
pkgname="${_name}-git"
pkgver=2.5.2.r3.g21f0408
pkgrel=1
pkgdesc='Archiver & backup program with fault tolerant compression (bleeding-edge version)'
url="https://github.com/kholtman/${_name}"
arch=('i686' 'x86_64')
license=('LicenseRef-Custom')
provides=("${_name}")
conflicts=("${_name}")
depends=('glibc')
makedepends=('git')

source=(
  "${_name}::git+${url}.git#branch=master"
  'LICENSE'
)

sha256sums=('SKIP'
            'd34be83fc92406bd5b3a8d3ac17b47e77d2795a1d833ce9ee0b33a17de21abfa')

pkgver() {
  cd "$srcdir/${_name}"
  git describe --long --tags | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

build() {
  cd "$srcdir/${_name}"

  CFLAGS+=" -Wno-old-style-definition"
  make
}

package() {
  cd "$srcdir/${_name}"

  install -D -m0755 "${_name}" "${pkgdir}/usr/bin/${_name}"
  install -D -m0644 "${_name}".1 "${pkgdir}/usr/share/man/man1/${_name}.1"

  # installing LICENSE
  # note that there is some discussion[1] about the state of this LICENSE
  # [1] https://bugzilla.redhat.com/show_bug.cgi?id=449037
  install -D -m0644 "${srcdir}/"LICENSE "${pkgdir}/"usr/share/licenses/${pkgname}/LICENSE
}


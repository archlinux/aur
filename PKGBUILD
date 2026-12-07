# Maintainer:  Vitalii Kuzhdin <vitaliikuzhdin@gmail.com>
# Contributor: nightuser <nightuser.android@gmail.com>
# Contributor: Antoine Pierlot-Garcin <antoine@bokbox.com>

pkgname="debsig-verify"
pkgver=0.35
pkgrel=1
pkgdesc="Debian package signature verification tool"
arch=(
  'aarch64'
  'armv7h'
  'i686'
  'loong64'
  'powerpc64le'
  'riscv64'
  'x86_64'
)
url="https://manpages.debian.org/unstable/debsig-verify/debsig-verify.1"
_url="https://git.dpkg.org/git/dpkg/debsig-verify.git"
license=(
  'GPL-2.0-or-later'
)
depends=(
  'dpkg>=1.22'
  'expat'
  'glibc'
  'gnupg'
  'libmd'
)
makedepends=(
  'git'
)
options=(
  'emptydirs'
)
_pkgsrc="${pkgname}"
source=(
  "${_pkgsrc}::git+${_url}#tag=${pkgver}?signed"
)
sha256sums=('e98fd57b9a5ca07700158afe4e45fc4f4baf264701fab678df00fb718eef21c3')
validpgpkeys=(
  '4F3E74F436050C10F5696574B972BF3EA4AE57A3' # Guillem Jover <guillem@debian.org>
)

build() {
  local configure_options=(
    --prefix='/usr'
    --sysconfdir='/etc'
  )

  cd "${srcdir}/${_pkgsrc}"
  ./autogen
  ./configure "${configure_options[@]}"
  make
}

check() {
  cd "${srcdir}/${_pkgsrc}/test"
  make check-local
}

package() {
  cd "${srcdir}/${_pkgsrc}"
  make DESTDIR="${pkgdir}" install

  cd "doc"
  install -vDm644 "policy-syntax.txt" "policy.dtd" -t "${pkgdir}/usr/share/doc/${pkgname}/policy-syntax.txt"
}

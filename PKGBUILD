# Maintainer: cvnb <narendrabharathi@gmail.com>
pkgname=gerbil-scheme-bin
_pkgname=gerbil-scheme
pkgver=0.19
_pkgver=0.19-1
pkgrel=1
pkgdesc="Gerbil is an opinionated dialect of Scheme designed for Systems Programming, with a state of the art macro and module system on top of the Gambit runtime."
arch=('x86_64')
url="https://cons.io"

_archive="${_pkgname}-${_pkgver}-x86_64.pkg.tar.zst"
source_x86_64=("https://github.com/mighty-gerbils/gerbil/releases/download/v${pkgver}/${_archive}")
noextract=("${_archive}")
sha256sums_x86_64=("85d1a64fe6d4debe2f23689189bc03b00bfbd6242ae47abd024f37878052458a")

license=('Apache-2.0 OR LGPL-2.1-or-later')
depends=('gcc' 'git' 'glibc' 'make' 'openssl' 'pkgconf' 'sqlite' 'zlib')
provides=("gerbil-scheme=${pkgver}")
conflicts=('gerbil-scheme')
options=('!strip' '!debug')

package() {
  bsdtar -xf "${srcdir}/${_archive}" -C "${pkgdir}" \
    --exclude='.PKGINFO' \
    --exclude='.MTREE' \
    --exclude='.BUILDINFO' \
    --exclude='.INSTALL' \
    --exclude='.CHANGELOG'

  install -Dm644 /dev/stdin "${pkgdir}/etc/profile.d/gerbil-scheme.sh" <<'EOF'
export PATH=/opt/gerbil/bin:$PATH
EOF
}

# vim:set ts=2 sw=2 et:

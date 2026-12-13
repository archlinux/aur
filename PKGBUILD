# Maintainer: jacopotediosi <jacopotediosi at gmail dot com>
# Contributor: envolution
# Contributor: Johannes Schleifenbaum <johannes [at] js-webcoding [dot] de>
# Contributor: Timo Sarawinski <muhviehstarr>

_TESTS=0 # Set to 1 to enable tests. Warning: they are slow and won't work well past firewalls.

pkgname='testssl.sh-git'
_pkgname='testssl.sh'
pkgver=3.3dev.snapshot.2611.r94.gd7853ed
pkgrel=1

pkgdesc="Testing TLS/SSL encryption (git version)"
arch=('any')
url="https://github.com/testssl/testssl.sh"
license=("GPL-2.0-only")

depends=(
  bash
  bind
  coreutils
  gawk
  grep
  openssl
  procps-ng
  sed
  util-linux
)
makedepends=(
  git
)
checkdepends=(
  perl
  perl-json
  perl-text-diff
)
optdepends=(
  'avahi: resolve .local (mDNS) hostnames'
  'curl: download CRLs and query the HSTS preload list (--phone-out)'
  'socat: STARTTLS injection check (CVE-2011-0411)'
  'xxd: faster hex conversion'
)

conflicts=('testssl.sh')
provides=('testssl.sh')

sha512sums=('SKIP')
b2sums=('SKIP')

source=(
  "${pkgname}::git+https://github.com/testssl/testssl.sh.git"
)

pkgver() {
  cd ${pkgname}
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd ${pkgname}

  # Point TESTSSL_INSTALL_DIR to where package() installs etc/.
  local _install_dir='TESTSSL_INSTALL_DIR="${TESTSSL_INSTALL_DIR:-"/usr/share/testssl.sh"}"'
  sed -i "s|^TESTSSL_INSTALL_DIR=[^ ]*|${_install_dir}|" testssl.sh
  grep -qF "${_install_dir}" testssl.sh || {
    echo "Could not set TESTSSL_INSTALL_DIR in testssl.sh" >&2
    return 1
  }
}

check() {
  cd ${pkgname}

  # These tests can take an extremely long time and rely on external services
  # and assume no port filtering both ways.  Default to off even if makepkg has
  # it enabled
  if [ $_TESTS == 1 ]; then
    TESTSSL_INSTALL_DIR="$(pwd)" prove -v
  else
    echo "Skipping check() based on PKGBUILD default. Edit the PKGBUILD to enable."
  fi
}

package() {
  cd ${pkgname}

  install -Dm 755 testssl.sh          "${pkgdir}/usr/bin/testssl"
  install -Dm 644 etc/* -t            "${pkgdir}/usr/share/testssl.sh/etc"
  install -Dm 644 Readme.md -t        "${pkgdir}/usr/share/doc/${_pkgname}"
  install -Dm 644 doc/testssl.1.md -t "${pkgdir}/usr/share/doc/${_pkgname}"
  install -Dm 644 doc/testssl.1 -t    "${pkgdir}/usr/share/man/man1"
}

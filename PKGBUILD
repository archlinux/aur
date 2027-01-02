# Maintainer: Marco Ziliani (rylos)
#
# ryface without compiling: repacks the Arch package that the project's CI builds from
# packaging/arch and attaches to each GitHub release. Installing never edits PAM.

pkgname=ryface-bin
_pkgname=ryface
pkgver=1.0.1
pkgrel=1
_srcrel=1   # pkgrel of the package attached to the release
pkgdesc='Windows Hello-style face login in pure Rust: IR liveness, neural recognition on the CPU (prebuilt)'
arch=(x86_64)
url='https://github.com/rylos/ryface'
license=('MIT OR Apache-2.0')
depends=(pam dbus polkit libgcc glibc)
optdepends=('systemd: sandboxed service unit, sysusers and tmpfiles')
provides=("ryface=$pkgver")
conflicts=(ryface)
install=ryface.install
options=(!strip !debug)
source=("$url/releases/download/v$pkgver/$_pkgname-$pkgver-$_srcrel-x86_64.pkg.tar.zst")
sha256sums=('9d27991a87bbfb198d73cc5b1a826cbdea1782e46fd8112c42d1de91485e3571')

package() {
  cp -a usr "$pkgdir/"
}

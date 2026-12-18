# Maintainer: TheElevatedOne <adam.mlady@elevated.ovh>

pkgname=deepskystacker-git
_pkgname=deepskystacker
_repo=DSSP
pkgver=6.3.0_r2_g8a39244
pkgrel=1
pkgdesc='Register and stack deep sky astrophotography images (git version)'
arch=('x86_64')
url='https://github.com/TheElevatedOne/DSSP'
license=('BSD-3-Clause')
depends=(
  'cfitsio'
  'exiv2'
  'glibc'
  'hicolor-icon-theme'
  'libgcc'
  'libgomp'
  'libraw'
  'libstdc++'
  'libtiff'
  'qt6-base'
  'qt6-svg'
  'zlib'
)
makedepends=(
  'boost'
  'cmake'
  'curl'
  'expat'
  'git'
  'ninja'
  'qt6-tools'
)
optdepends=(
  'kchmviewer: show the built-in help'
)
provides=("$_pkgname")
conflicts=("$_pkgname")
# Upstream only releases builds without LTO; with it the link fails
options=('!lto')
# DSSP holds the build scripts and pins the upstream DeepSkyStacker sources and
# the two libraries that are not packaged (built statically) as submodules
source=("$_repo::git+$url.git"
        'DSS::git+https://github.com/deepskystacker/DSS.git'
        'SmtpClient-for-Qt::git+https://github.com/bluetiger9/SmtpClient-for-Qt.git'
        'skyshot-solver::git+https://github.com/perdrix52/skyshot-solver.git')
sha256sums=('SKIP' 'SKIP' 'SKIP' 'SKIP')

pkgver() {
  cd "$_repo"
  git describe --tags --long --abbrev=7 | sed 's/\([^-]*-g\)/r\1/;s/-/_/g'
}

prepare() {
  cd "$_repo"
  git submodule init
  git config submodule.DSS.url "$srcdir/DSS"
  git config submodule.deps/SmtpClient-for-Qt.url "$srcdir/SmtpClient-for-Qt"
  git config submodule.deps/skyshot-solver.url "$srcdir/skyshot-solver"
  git -c protocol.file.allow=always submodule update --no-recommend-shallow
}

build() {
  "$_repo/scripts/linux/build-system.sh" build \
    --src "$_repo/DSS" --build "$srcdir/build" --qt /usr
}

package() {
  "$_repo/scripts/linux/build-system.sh" install \
    --src "$_repo/DSS" --build "$srcdir/build" --prefix /usr --destdir "$pkgdir"
  install -Dm644 "$_repo/DSS/LICENSE" -t "$pkgdir/usr/share/licenses/$pkgname"
  rm -r "$pkgdir/usr/share/licenses/deepskystacker"
}

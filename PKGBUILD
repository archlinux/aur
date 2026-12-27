# Maintainer: Masahiro Kitagawa <arctica0316@gmail.com>
# Contributor: alexisph@gmail.com
# Contributor: <trash@ps3zone.org>
# Contributor: Rikles <style.boubou@gmail.com>
# Contributor: N30N <archlinux@alunamation.com>

pkgname=lightzone
pkgver=5.1.2
pkgrel=1
pkgdesc="Open-source professional-level digital darkroom software"
url="https://github.com/ktgw0316/LightZone/"
license=("BSD-3-Clause")
arch=("x86_64")
conflicts=('lightzone-git')
provides=('lightzone')
depends=(
    'gcc-libs'
    'glibc'
    'hicolor-icon-theme'
    'java-runtime>=25'
    'lcms2'
    'lensfun'
    'libjpeg-turbo'
    'libtiff'
    'libraw'
    'libxext'
    'libxrender'
    'libxtst'
)
makedepends=('java-environment>=25'
    'autoconf'
    'gcc'
    'make'
    'git'
    'libx11'
    'pkgconf'
)

_git_url=${url}
_git_rev=6b1b9d4d47b396a7c4899f4af3094916d0bc4434
source=("${_git_url}/archive/${_git_rev}.zip")
sha256sums=('488cb364482d5ec5419ae3782f9d7ba61520b8b5aaa252708bb1ee1126234c0f')

prepare() {
  cd "${srcdir}/LightZone-${_git_rev}/"
}

build() {
  # https://github.com/Aries85/LightZone/issues/218#issuecomment-357868376
  MAKEFLAGS="-j1"

  cd "${srcdir}/LightZone-${_git_rev}/"
  JAVA_HOME=/usr/lib/jvm/default ./gradlew jpackageImage -x test
}

package() {
  cd "${srcdir}/LightZone-${_git_rev}/"

  _libexecdir=/usr/lib
  install -Dt "${pkgdir}/${_libexecdir}/${pkgname}" lightcrafts/build/resources/main/native/*.so

  _javadir=/usr/share/java
  _jardir="${pkgdir}/${_javadir}/${pkgname}"
  install -Dt "${_jardir}" linux/build/jpackage/lightzone/lib/app/*.jar

  # create icons and shortcuts
  _datadir=/usr/share
  install -Dt "${pkgdir}/${_datadir}/applications" linux/products/lightzone.desktop -m644
  install -Dt "${pkgdir}/${_datadir}/metainfo" linux/products/io.github.ktgw0316.LightZone.metainfo.xml -m644
  cp -a linux/icons "${pkgdir}/${_datadir}/"

  _bindir=/usr/bin
  install -Dt "${pkgdir}/${_bindir}" "lightcrafts/build/resources/main/native/dcraw_lz"
  install -t  "${pkgdir}/${_bindir}" "linux/products/${pkgname}"

  _licensedir=/usr/share/licenses
  install -Dt "${pkgdir}/${_licensedir}/${pkgname}/BSD-3-Clause.txt" COPYING -m644
}

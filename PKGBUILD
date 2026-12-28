# Generated from KBUILD.kl by maur; do not edit by hand.
# Maintainer: s-k <aur at kzhrv most-common gtld>
pkgname=qt-design-studio
pkgver=4.8.3
pkgrel=1
pkgdesc='UI design and development environment for Qt Quick applications (built from source)'
arch=('x86_64')
url='https://www.qt.io/product/ui-design-tools'
license=('GPL-3.0-only WITH Qt-GPL-exception-1.0')
depends=(
  'bash'
  'glib2'
  'glibc'
  'libarchive'
  'libgcc'
  'libglvnd'
  'libsecret'
  'libstdc++'
  'libxkbcommon'
  'qt6-5compat'
  'qt6-base'
  'qt6-declarative'
  'qt6-networkauth'
  'qt6-positioning'
  'qt6-quick3d'
  'qt6-quicktimeline'
  'qt6-shadertools'
  'qt6-svg'
  'qt6-tools'
  'qt6-webchannel'
  'qt6-webengine'
  'qt6-websockets'
)
makedepends=(
  'cmake'
  'ninja'
  'patch'
  'python'
)
optdepends=(
  'cmake: export and build CMake Qt Quick projects'
  'git: version control integration'
  'ninja: fast builds for exported CMake projects'
)
options=('!debug')
source=(
  "qt-creator-qds-${pkgver}.tar.gz::https://github.com/qt-creator/qt-creator/archive/dfa9842956e730344e98b0aa20a2e38d42d24a29.tar.gz"
  'qtquickdesigner-components-4.8.tar.gz::https://github.com/qt-labs/qtquickdesigner-components/archive/04d81a7514e66b571e51e416a9ce85964d9f81cb.tar.gz'
  'efsw-1.5.0.tar.gz::https://github.com/SpartanJ/efsw/archive/refs/tags/1.5.0.tar.gz'
  'qds-qml-import-override-4.8.0-beta4.tar.gz::https://git.qt.io/design-studio/qds-qml-import-override/-/archive/qds-4.8.0-beta4/qds-qml-import-override-qds-4.8.0-beta4.tar.gz'
  'qt612-compat.patch'
)
sha256sums=(
  '20adebc682044909613ce986de92b0f459ca3b4b933bbd6ba523054f82d0ed29'
  'b44d08cd99b96ecc9c381aeb48e023e63bf45f42b3dc43e3cf664d1a91bdb39e'
  '20421778fd59a845393ff6a7a1f461228574fe5062b1bf5f82d533c0d25a41bd'
  'ef0f32baf4973de842c596a86a396e9aaf5f45cf70cca0fac44f5c46bdcfe9b9'
  'eed5692cae846c4b1764026746eadef5cbdd4f4ec2290c2fd2beb63ae9c6bf34'
)
xdata=(
  'tangled.feedback.title=package-feedback'
  'tangled.feedback.uri=at://did:plc:5tcgzbgdjdtgnrmoo54zewa4/org.tangled.track.ticket/1'
)

export LC_CTYPE=C.UTF-8

prepare() {
  local SRCDIR="$srcdir"
  mv "$SRCDIR/qt-creator-dfa9842956e730344e98b0aa20a2e38d42d24a29" "$SRCDIR/qt-creator"
  mv "$SRCDIR/qtquickdesigner-components-04d81a7514e66b571e51e416a9ce85964d9f81cb" "$SRCDIR/qtquickdesigner-components"
  mv "$SRCDIR/efsw-1.5.0" "$SRCDIR/efsw"
  mv "$SRCDIR/qds-qml-import-override-qds-4.8.0-beta4" "$SRCDIR/qml-override"
  patch -d "$SRCDIR/qt-creator" -Np1 -i "$SRCDIR/qt612-compat.patch"
}

build() {
  local SRCDIR="$srcdir"
  cmake -S "$SRCDIR/qtquickdesigner-components" -B "$SRCDIR/build-components" -G Ninja "-DCMAKE_BUILD_TYPE=Release" "-DCMAKE_INSTALL_PREFIX=/opt/qt-design-studio"
  cmake --build "$SRCDIR/build-components"
  cmake -S "$SRCDIR/qt-creator" -B "$SRCDIR/build-qds" -G Ninja "-DCMAKE_BUILD_TYPE=Release" "-DCMAKE_INSTALL_PREFIX=/opt/qt-design-studio" "-DBUILD_DESIGNSTUDIO=ON" "-DSHOW_BUILD_DATE=OFF" "-DFETCHCONTENT_FULLY_DISCONNECTED=ON" "-DFETCHCONTENT_SOURCE_DIR_EFSW=$SRCDIR/efsw" "-DFETCHCONTENT_SOURCE_DIR_QDS_QML_IMPORT_OVERRIDE=$SRCDIR/qml-override" "-DQDS_AUTO_INSTALL_QUICK_DESIGNER_COMPONENTS=OFF" "-DGO_BIN=GO_BIN-NOTFOUND" "-DWITH_TESTS=OFF" -Wno-author
  cmake --build "$SRCDIR/build-qds"
}

package() {
  local NAME="$pkgname"
  local SRCDIR="$srcdir"
  local PKGDIR="$pkgdir"
  local OPTDIR="$PKGDIR/opt/qt-design-studio"
  env "DESTDIR=$PKGDIR" cmake --install "$SRCDIR/build-qds"
  cmake --install "$SRCDIR/build-components" --prefix "$OPTDIR"
  test -x "$OPTDIR/bin/qtdesignstudio"
  test -x "$OPTDIR/libexec/qtcreator/qmlpuppet-4.8.3"
  install -d "$PKGDIR/usr/bin"
  install -Dm755 /dev/stdin "$PKGDIR/usr/bin/qtdesignstudio" <<'KBUILD_EOF'
#!/bin/sh
export LD_LIBRARY_PATH="/opt/qt-design-studio/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export QML_IMPORT_PATH="/opt/qt-design-studio/lib/qt6/qml${QML_IMPORT_PATH:+:$QML_IMPORT_PATH}"
exec /opt/qt-design-studio/bin/qtdesignstudio "$@"
KBUILD_EOF
  install -Dm644 "$OPTDIR/share/applications/io.qt.qtdesignstudio.desktop" "$PKGDIR/usr/share/applications/io.qt.qtdesignstudio.desktop"
  install -Dm644 "$OPTDIR/share/metainfo/io.qt.qtdesignstudio.appdata.xml" "$PKGDIR/usr/share/metainfo/io.qt.qtdesignstudio.appdata.xml"
  install -d "$PKGDIR/usr/share/icons"
  cp -a "$OPTDIR/share/icons/hicolor" "$PKGDIR/usr/share/icons/"
  install -Dm644 "$SRCDIR/qt-creator/LICENSES/LICENSE.GPL3-EXCEPT" "$PKGDIR/usr/share/licenses/$NAME/LICENSE.GPL3-EXCEPT"
}

# Maintainer: Elmar Athmer <elmar+aur at athmer dot org>
pkgname=reg2
pkgver=0.10.0
pkgrel=1
_commit=93de89380ab372ef86ff086cc6ae9b1dad0c88ed
_appid=io.github.reG2_project.reG2
pkgdesc='Native source port of Grand Theft Auto 2 (requires the original game data)'
arch=('x86_64')
url='https://github.com/reG2-project/reG2'
# port/ is AGPL-3.0-or-later; the reconstructed game code in Source/ is unlicensed.
license=('AGPL-3.0-or-later' 'LicenseRef-unlicensed-gta2-decompilation')
depends=('sdl3' 'libarchive' 'unshield' 'glibc' 'libstdc++' 'libgcc' 'hicolor-icon-theme')
makedepends=('clang' 'lld' 'cmake' 'ninja' 'python' 'openal')
optdepends=('openal: 3D positional sound')
options=('!lto')
install=$pkgname.install
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('875716b2691c7b8e80e393c0a0f71442fcfa4a3f462d61fdab13c7306265c789')

build() {
  cd "reG2-$pkgver"
  # The decompiled game keeps the original's memory layout and writes past declared struct members
  # (Gang::mName[4] holds full gang names): Arch's fortify and libstdc++ assertions abort on it.
  CFLAGS=${CFLAGS//-Wp,-D_FORTIFY_SOURCE=[0-9]/}
  CXXFLAGS=${CXXFLAGS//-Wp,-D_FORTIFY_SOURCE=[0-9]/}
  CXXFLAGS=${CXXFLAGS//-Wp,-D_GLIBCXX_ASSERTIONS/}
  # Keep git from picking up an enclosing repository (e.g. the AUR checkout) as the source tree's commit:
  # the network game compares it when joining, so it must be the tag's.
  export GIT_CEILING_DIRECTORIES="$srcdir"
  export GTA2_COMMIT=$_commit
  cmake -S port -B build -G Ninja \
    -DCMAKE_TOOLCHAIN_FILE="$PWD/port/toolchain-linux64-clang.cmake" \
    -DCMAKE_BUILD_TYPE=RelWithDebInfo \
    -DGTA2_VERSION=$pkgver \
    -DGTA2_UPDATE_CHECK=OFF
  ninja -C build
}

check() {
  cd "reG2-$pkgver"
  ctest --test-dir build --output-on-failure
}

package() {
  cd "reG2-$pkgver"
  install -Dm755 build/reg2 "$pkgdir/usr/bin/reg2"

  sed "s|@APP_ID@|$_appid|g" port/packaging/linux/reG2.desktop |
    install -Dm644 /dev/stdin "$pkgdir/usr/share/applications/$_appid.desktop"
  install -Dm644 port/resources/reg2_256.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$_appid.png"
  install -Dm644 port/resources/reg2_512.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$_appid.png"

  install -Dm644 README.md "$pkgdir/usr/share/doc/$pkgname/README.md"
  install -Dm644 port/README.md "$pkgdir/usr/share/doc/$pkgname/README-port.md"
  install -Dm644 port/LICENSE port/NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}

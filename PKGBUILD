# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=jcef-jetbrains-git
pkgdesc="A simple framework for embedding Chromium-based browsers into Java-based applications. (Used for JetBrainsRuntime)"
pkgver=150.0.14.api1.21.r1249.160a2091
pkgrel=1
arch=('x86_64')
url="https://github.com/JetBrains/jcef"
license=('BSD-3-Clause')
depends=('java-runtime' 'libxcursor' 'at-spi2-atk' 'libxkbcommon' 'libxcomposite' 'mesa' 'libcups' 'pango' 'libxrandr' 'alsa-lib' 'nss' 'libxdamage')
makedepends=('jdk21-openjdk' 'cmake' 'git' 'ninja' 'python' 'ant' 'unzip' 'zip')
source=("git+$url.git#branch=dev"
        "boost-locale-cmake-4.5.patch")
sha256sums=('SKIP'
            '082b5182012252f37be64ddbe2da9accf0217632b8750f72c9e7bb3c12dcbcaa')
provides=('jcef-jetbrains')
conflicts=('jcef-jetbrains')

pkgver() {
    cd jcef
    ver=$(cat build.xml | grep \"jcef.version\" | cut -d \" -f 4 | sed -e "s/\(.*\)-.*-chromium-.*-api-\(.*\)/\1.api\2/g" -e 's/-${jcefBranch}-${buildNumber}//')
    count=$(git rev-list --count HEAD)
    sha=$(git rev-parse --short HEAD)
    echo "$ver.r$count.$sha"
}

prepare() {
    cd jcef
    # Fetch vcpkg here instead of during build() (jcef's CMake would do it otherwise)
    git submodule update --init third_party/vcpkg
    # Backport microsoft/vcpkg#55069: boost-locale 1.91 fails to configure with CMake >= 4.5
    # (boostorg/locale#274). Drop once jcef bumps its vcpkg submodule past that fix.
    cp "$srcdir/boost-locale-cmake-4.5.patch" third_party/vcpkg/ports/boost-locale/fix-source-group.patch
    sed -i '/HEAD_REF master/a\    PATCHES\n        fix-source-group.patch' third_party/vcpkg/ports/boost-locale/portfile.cmake
}

build() {
    cd $srcdir/jcef
    export CFLAGS=${CFLAGS/-Wp,-D_FORTIFY_SOURCE=3/}
    export CXXFLAGS=${CXXFLAGS/-Wp,-D_FORTIFY_SOURCE=3/}
    sed -i "s/make -j4/make/g" ./jb/tools/linux/build_native.sh
    JAVA_HOME=/usr/lib/jvm/java-21-openjdk ./jb/tools/linux/build.sh all
}

package() {
    cd $srcdir/jcef
    mkdir -p $pkgdir/usr/lib/jcef-jetbrains
    tar -xvf jcef_linux_x64.tar.gz -C $pkgdir/usr/lib/jcef-jetbrains --no-same-owner
    install -Dm644 LICENSE.txt $pkgdir/usr/share/licenses/jcef-jetbrains/LICENSE
}

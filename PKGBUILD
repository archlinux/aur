# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=jcef-jetbrains-git
pkgdesc="A simple framework for embedding Chromium-based browsers into Java-based applications. (Used for JetBrainsRuntime)"
pkgver=150.0.14.api1.21.r1237.007a9cfd
pkgrel=1
arch=('x86_64')
url="https://github.com/JetBrains/jcef"
license=('BSD-3-Clause')
depends=('java-runtime' 'libxcursor' 'at-spi2-atk' 'libxkbcommon' 'libxcomposite' 'mesa' 'libcups' 'pango' 'libxrandr' 'alsa-lib' 'nss' 'libxdamage')
makedepends=('jdk21-openjdk' 'cmake' 'git' 'ninja' 'python' 'ant' 'unzip' 'zip')
source=("git+$url.git#branch=dev")
sha256sums=('SKIP')
provides=('jcef-jetbrains')
conflicts=('jcef-jetbrains')

pkgver() {
    cd jcef
    ver=$(cat build.xml | grep \"jcef.version\" | cut -d \" -f 4 | sed -e "s/\(.*\)-.*-chromium-.*-api-\(.*\)/\1.api\2/g" -e 's/-${jcefBranch}-${buildNumber}//')
    count=$(git rev-list --count HEAD)
    sha=$(git rev-parse --short HEAD)
    echo "$ver.r$count.$sha"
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

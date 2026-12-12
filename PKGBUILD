# Maintainer: CelDaemon <celdaemon at voidgroup dot net>

_major=25
_minor=0.5.1
_build=635.117

_javadir="/usr/lib/jvm/java-$_major-jetbrains"

pkgname=jdk$_major-jetbrains-bin
pkgver="$_major.${_minor}b$_build"
pkgrel=1
pkgdesc="Java Development Kit by Jetbrains"
arch=('x86_64' 'aarch64')
url="https://github.com/JetBrains/JetBrainsRuntime"
license=('GPL-2.0-or-later')
depends=(
    'java-runtime-common' 
    'ca-certificates-utils'
    'java-environment-common'
)
provides=(
    "jdk$_major-jetbrains"
    "java-environment=$_major"
    "java-environment-jetbrains=$_major"
    "java-runtime=$_major"
    "java-runtime-jetbrains=$_major"
    "jre$_major-jetbrains=$pkgver-$pkgrel"
    "java-runtime-headless=$_major"
    "java-runtime-headless-jetbrains=$_major"
    "jre$_major-jetbrains-headless=$pkgver-$pkgrel"
)
conflicts=("jdk$_major-jetbrains" "jre$_major-jetbrains" "jre$_major-jetbrains-headless")
source_x86_64=("$pkgname-$pkgver-x86_64.tar.gz::https://cache-redirector.jetbrains.com/intellij-jbr/jbrsdk-$_major.$_minor-linux-x64-b$_build.tar.gz")
sha512sums_x86_64=('fa55f740a8d15d25bcb6953cc4bab75803f9ddc22436981232b074ef54277f1e9619635328a62595e467cbf1ee00b95d23f93cf49f6ffb1b00c68f99a16ac14a')
source_aarch64=("$pkgname-$pkgver-aarch64.tar.gz::https://cache-redirector.jetbrains.com/intellij-jbr/jbrsdk-$_major.$_minor-linux-aarch64-b$_build.tar.gz")
sha512sums_aarch64=('161f7572d89e8a010d155b08360ef6765779ffb858fabe40fffe6ddc0099776185ce0718fede9974abc68cbc593c4a936a914c58367d1a305deec1523ec7e9f9')

package() {
    local _arch
    if [ "$CARCH" = 'x86_64' ]
    then
        _arch='x64'
    else
        _arch="$CARCH"
    fi
    cd "jbrsdk-$_major.$_minor-linux-$_arch-b$_build"

    install -dm 755 "$pkgdir$_javadir"
    cp -a bin include jmods lib release "$pkgdir$_javadir"

    install -dm 755 "$pkgdir/usr/share/licenses"
    cp -ar legal "$pkgdir/usr/share/licenses/$pkgname"
    ln -s "/usr/share/licenses/$pkgname" "$pkgdir$_javadir/legal"

    install -dm 755 "$pkgdir/etc"
    cp -ar conf "$pkgdir/etc/$pkgname"
    ln -s "/etc/$pkgname" "$pkgdir$_javadir/conf"
}

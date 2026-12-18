# Maintainer: guglovich <guglovich164@gmail.com>
# Created with assistance from Hy4 flash.

pkgname=l2pe-git
pkgver=2.4.0.r23.gbca6fbb
pkgrel=2
pkgdesc="Lineage 2 unreal object properties editor"
# jre8-openjdk and java8-openjfx-bin are x86_64-only; the app is pinned to
# JavaFX 8 because newer JavaFX versions do not work with L2pe.
arch=('x86_64')
url="https://github.com/acmi/L2pe"
license=('MIT')
depends=('jre8-openjdk' 'java8-openjfx-bin')
makedepends=('git' 'jdk8-openjdk')
provides=('l2pe')
conflicts=('l2pe')
source=("git+https://github.com/acmi/L2pe.git"
        "l2pe.sh"
        "l2pe.desktop")
sha256sums=('SKIP'
            '710035704881964b7e1101b1f31527f359da01deac6b7776d09100fcb99c983b'
            'c756b6578b0fcab4cfabcafcfbe17050f192e94257f4a78e056381f30b9f6cb4')

pkgver() {
    cd "L2pe"
    _ver=$(grep -E "^version '.*'" build.gradle | sed -n "s/^version '\(.*\)'/\1/p")
    printf "%s.r%s.g%s" "$_ver" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
    cd "L2pe"
    chmod +x gradlew
}

build() {
    cd "L2pe"
    export JAVA_HOME=/usr/lib/jvm/java-8-openjdk
    ./gradlew jar
}

package() {
    # Install L2pe
    cd "L2pe"
    install -Dm644 "build/libs/L2pe.jar" "$pkgdir/usr/share/java/l2pe/L2pe.jar"
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"

    # Install launcher and desktop entry
    cd "$srcdir"
    install -Dm755 "l2pe.sh" "$pkgdir/usr/bin/l2pe"
    install -Dm644 "l2pe.desktop" "$pkgdir/usr/share/applications/l2pe.desktop"
}

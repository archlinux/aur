# Maintainer: Sergio Davies <sergio.davies@gmail.com>
# BugHex built from source, run with the system's Java.

pkgname=bughex
pkgver=0.4.1
pkgrel=1
pkgdesc="Hexagonal bug strategy game for two, compatible with Hive: a port of the Mzinga engine and AI, with network play against phones and computers"
arch=('x86_64')
url="https://github.com/sergiodavies/BugHex"
license=('GPL-3.0-or-later' 'MIT' 'Apache-2.0')
depends=('java-runtime>=17' 'hicolor-icon-theme' 'fontconfig' 'freetype2' 'libxrender' 'libxtst' 'libxi')
# Gradle 8.14 and the Kotlin plugin can't run on a newer JDK than 24, whatever the default Java is
makedepends=('jdk21-openjdk')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "bughex.sh"
        "bughex.desktop")
sha256sums=('3556baefc2f3dfdaa559f439814a160dfff15c16d87df37031ee39c7414c6553'
            '8e8889282950e43069f86a69ace4fb3c0f1a604bb0f437d587d7b880e3735a27'
            '0e3912d301864ce83acfbc1ab8c32bb342e016467af9ebcc3722aade6e391d37')

_gradle() {
  # The Gradle wrapper downloads Gradle and the build's libraries into $srcdir, not ~/.gradle
  JAVA_HOME=/usr/lib/jvm/java-21-openjdk GRADLE_USER_HOME="$srcdir/gradle-home" \
    ./gradlew --no-daemon --console=plain "$@"
}

build() {
  cd "BugHex-$pkgver"
  # Builds only the desktop app: no Android SDK needed
  _gradle :desktop:packageUberJarForCurrentOS
}

check() {
  cd "BugHex-$pkgver"
  # The tests need no screen: without a display Java runs them headless. A DISPLAY that refuses
  # the connection (as from some Wayland sessions) would fail every one of them instead.
  (unset DISPLAY; _gradle :engine:test :desktop:test)
}

package() {
  cd "BugHex-$pkgver"
  install -Dm644 "desktop/build/compose/jars/BugHex-linux-x64-$pkgver.jar" "$pkgdir/usr/share/java/bughex/bughex.jar"
  install -Dm755 "$srcdir/bughex.sh" "$pkgdir/usr/bin/bughex"
  install -Dm644 "$srcdir/bughex.desktop" "$pkgdir/usr/share/applications/bughex.desktop"
  install -Dm644 desktop/icons/bughex.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/bughex.png"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" \
    LICENSE LICENSE-APP-STORE-EXCEPTION.md LICENSE-Mzinga.md LICENSE-dotnet-runtime.txt NOTICE.md
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md CHANGELOG.md
}

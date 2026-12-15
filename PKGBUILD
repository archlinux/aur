#AUR package maintainer: L1oly, Cogfly creator: Nix-main on Github
pkgname=cogfly-git
pkgver=5117deb
pkgrel=1
pkgdesc="A cross-platform mod manager for Hollow Knight: Silksong. (Git)"
arch=(x86_64)
url="https://github.com/Nix-main/Cogfly"
license=('GPL-3.0-only')
depends=('hicolor-icon-theme' 'zenity')
makedepends=('git' 'java-environment=25')
conflicts=('cogfly-bin' 'cogfly')
options=(!strip)
source=("git+https://github.com/Nix-main/Cogfly.git"
        "fix-cogfly.desktop.diff"
        "ver-to-git.diff")
sha256sums=('SKIP'
            'SKIP'
            'SKIP')

pkgver() {
  cd "${srcdir}/Cogfly"
  git describe --long --tags 2>/dev/null | sed 's/\([^-]*-\)*g/r/;s/-/./g' ||
  printf "1.3.0.r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "${srcdir}/Cogfly"
  git apply ../fix-cogfly.desktop.diff
  git apply ../ver-to-git.diff  
}

build() {
  export JAVA_HOME=/usr/lib/jvm/default
  cd "${srcdir}/Cogfly"
  chmod +x ./gradlew
  ./gradlew clean shadowJar
  mkdir -p out
  "$JAVA_HOME/bin/jpackage" \
            --input build/libs \
            --main-jar Cogfly-git.jar \
            --name cogfly \
            --type app-image \
            --icon resources/icons/icon.png \
            --app-version ${pkgver} \
            --dest out

}

package() {
  install -dm755 "${pkgdir}/opt/Cogfly"
  cp -a "Cogfly/out/cogfly/"* "${pkgdir}/opt/Cogfly/"

  install -dm755 "${pkgdir}/usr/bin"
  ln -s "/opt/Cogfly/bin/cogfly" "${pkgdir}/usr/bin/cogfly"

  install -Dm644 ${srcdir}/Cogfly/resources/linux/Cogfly.desktop \
    "${pkgdir}/usr/share/applications/cogfly.desktop"
  install -Dm644 ${srcdir}/Cogfly/resources/icons/icon.png \
    "${pkgdir}/usr/share/icons/hicolor/128x128/apps/cogfly.png"
}

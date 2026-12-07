# Maintainer: Anton Karmanov <bergentroll+aur@disroot.org>
# With heartfelt help from Kimi for Coding (via OpenCode)

# NOTE: Upstream AppImage bundled with JetBrains Runtime which resolves
# HiDPI scaling.
#
# If UI is too small, tune Exec command:
#
#   env JAVA_TOOL_OPTIONS=-Dsun.java2d.uiScale=2 /usr/bin/tasks-org
#

pkgname='tasks-org'
pkgver='15.14.2'
pkgrel=1
pkgdesc='Open source to-do list with synchronization'
arch=('x86_64' 'aarch64')
url='https://tasks.org/'
license=('GPL-3.0-only')
depends=('java-runtime>=25' 'bash' 'hicolor-icon-theme')
makedepends=('gradle' 'java-environment>=25' 'zip')
source=(
  "${pkgname}-${pkgver}.tar.gz::https://github.com/tasks/tasks/archive/refs/tags/$pkgver.tar.gz"
  "${pkgname}.desktop"
  "${pkgname}.sh"
)
b2sums=(
  '75b1527401c5a4967f7e1568922da29384906624c6e3f280ea2033cbe469e5fbf1128367c68e16fabe4669eac6229ea7b45e451d6b8d4a30c2f25b41e7f1b2ca'
  'SKIP'
  'SKIP'
)
sha512sums=(
  '8246f249bf082b159767f587f907a65f56567ad2852301475e141b3b9e15aa4bf3037a871b3e5bc2f79e5dc00517a477134bfeedf9cb1af7388d0216c77b970f'
  'SKIP'
  'SKIP'
)

build() {
  cd "$srcdir/tasks-$pkgver"

  # Stub SQLite cross-platform builds with gradle files patching
  mkdir -p \
    "${srcdir}/sqlite-natives/natives/windows_arm64" \
    "${srcdir}/sqlite-natives/natives/osx_x64"
  touch \
    "${srcdir}/sqlite-natives/natives/windows_arm64/sqliteJni.dll" \
    "${srcdir}/sqlite-natives/natives/osx_x64/libsqliteJni.dylib"

  gradle --no-daemon \
      -Prelease \
      -PsqliteNatives="${srcdir}/sqlite-natives" \
      ':composeApp:packageUberJarForCurrentOS'
}

package() {
  cd "${srcdir}/tasks-${pkgver}"

  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  local jar
  jar=$(echo composeApp/build/compose/jars/tasks-org-linux-*.jar)
  install -Dm644 "$jar" "${pkgdir}/usr/share/java/${pkgname}/${pkgname}.jar"

  # Drop the signature files to launch with `java -jar`
  zip -qd "${pkgdir}/usr/share/java/${pkgname}/${pkgname}.jar" \
      'META-INF/*.SF' 'META-INF/*.RSA' 'META-INF/*.DSA' || true

  install -Dm755 "${srcdir}/${pkgname}.sh" "${pkgdir}/usr/bin/${pkgname}"

  install -Dm644 "${srcdir}/${pkgname}.desktop" \
      "${pkgdir}/usr/share/applications/${pkgname}.desktop"
  install -Dm644 graphics/icon.svg \
      "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${pkgname}.svg"
  install -Dm644 graphics/icon.png \
      "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
}

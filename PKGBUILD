# Maintainer: Xircon/Xircom (xircon@xircon.net)
pkgname=visualvm-git
pkgver=2.2.2.r104235.g369fbf41c
pkgrel=1
pkgdesc="Visual tool integrating commandline JDK tools and lightweight profiling capabilities (master branch with JDK 27 support)"
arch=('x86_64')
url="https://visualvm.github.io/"
license=('GPL-2.0-only WITH Classpath-exception-2.0')
depends=('java-environment>=27' 'which' 'sh')
makedepends=('git' 'apache-ant' 'jdk8-openjdk' 'unzip')
provides=('visualvm')
conflicts=('visualvm')
backup=('etc/visualvm/visualvm.conf')

_gh="github.com"
_repo="oracle/visualvm.git"
_nb_trim="oracle/visualvm/releases/download/2.2/nb220_platform_20250323.zip"
_arch_pkg="gitlab.archlinux.org/archlinux/packaging/packages/visualvm/-/raw/main"

source=(
  "visualvm::git+https://${_gh}/${_repo}"
  "https://${_gh}/${_nb_trim}"
  "https://${_arch_pkg}/visualvm.desktop"
  "https://${_arch_pkg}/icon.png"
)
noextract=('nb220_platform_20250323.zip')
sha256sums=('SKIP'
            'SKIP'
            'e820807e8d78446cf156a3947d97856e24865bb0d8c957e9ce2fed309c737441'
            '452fbd85c968ec7176c5894bc4106b7e25310314d44278d807510675b6a5c864')

pkgver() {
  cd "${srcdir}/visualvm"
  printf "2.2.2.r%s.g%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

prepare() {
  cd "${srcdir}/visualvm/visualvm"
  rm -rf netbeans
  unzip -q "${srcdir}/nb220_platform_20250323.zip" -d .
}

build() {
  cd "${srcdir}/visualvm/visualvm"
  export JAVA_HOME=/usr/lib/jvm/java-8-openjdk
  export PATH="${JAVA_HOME}/bin:${PATH}"

  ant build-zip
}

package() {
  cd "${srcdir}/visualvm/visualvm"

  install -dm755 "${pkgdir}/usr/share"
  unzip -q dist/visualvm.zip -d "${pkgdir}/usr/share/"

  # Match mainline Arch layout: move etc/ to /etc/visualvm and symlink back
  install -dm755 "${pkgdir}/etc/visualvm"
  cp -R "${pkgdir}/usr/share/visualvm/etc/"* "${pkgdir}/etc/visualvm/"
  rm -rf "${pkgdir}/usr/share/visualvm/etc"
  ln -s /etc/visualvm "${pkgdir}/usr/share/visualvm/etc"

  # Set default JDK to 27 and enable font anti-aliasing from mainline PKGBUILD
  sed -i \
    -e 's|#visualvm_jdkhome="/path/to/jdk"|visualvm_jdkhome="/usr/lib/jvm/java-27-openjdk"|' \
    -e 's|visualvm_default_options="|visualvm_default_options="-J-Dawt.useSystemAAFontSettings=on |' \
    "${pkgdir}/etc/visualvm/visualvm.conf"

  # Clean up Windows/macOS binaries
  find "${pkgdir}/usr/share/visualvm" \( -name "*.exe" -o -name "*.dll" \) -delete
  rm -rf "${pkgdir}/usr/share/visualvm/profiler/lib/deployed/jdk15"
  rm -rf "${pkgdir}/usr/share/visualvm/profiler/lib/deployed/jdk16/windows"*
  rm -rf "${pkgdir}/usr/share/visualvm/profiler/lib/deployed/jdk16/mac"*

  # Symlink executable into /usr/bin
  install -dm755 "${pkgdir}/usr/bin"
  ln -s /usr/share/visualvm/bin/visualvm "${pkgdir}/usr/bin/visualvm"

  # Install desktop entry, icon, and license matching mainline paths
  install -Dm644 "${srcdir}/icon.png" -t "${pkgdir}/usr/share/visualvm"
  install -Dm644 "${srcdir}/visualvm.desktop" -t "${pkgdir}/usr/share/applications"
  install -Dm644 "${srcdir}/visualvm/LICENSE.txt" -t "${pkgdir}/usr/share/licenses/${pkgname}"
}


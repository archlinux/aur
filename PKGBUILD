# The whsp command-line client, built from source. The prebuilt package is `whsp-cli-bin`; whsp-server is never packaged.
#
# The build downloads what Gradle needs (Gradle itself, the Kotlin/Native compiler and its LLVM toolchain, Maven
# dependencies), about 2 GB on disk. It all goes under $srcdir, never ~/.gradle or ~/.konan, and none of it is installed.

pkgname=whsp-cli
pkgver=1.4.0
pkgrel=1
pkgdesc='End-to-end encrypted push notifications from the terminal: send alerts to your phone from scripts, cron and CI (ntfy alternative)'
# x86_64 only: Kotlin/Native has no compiler for an ARM Linux host. On aarch64, use whsp-cli-bin.
arch=('x86_64')
url='https://whsp.dev/'
# PolyForm Strict 1.0.0 with two additional permissions (whsp's LICENSE): no SPDX identifier covers it, so it's installed.
license=('LicenseRef-whsp')
# Runtime: what readelf -d lists as NEEDED (libc, libm, libpthread, librt, libdl: glibc; libgcc_s: libgcc; libz: zlib).
# libcurl and OpenSSL are bundled, not linked. ca-certificates: the bundled curl reads the system's certificates.
depends=('glibc' 'libgcc' 'zlib' 'ca-certificates')
# Build-only: the JDK runs Gradle, and whsp never needs it to run (it's a native binary); `makepkg -sir` removes it again
# after building. 25 because Gradle 9.9 is checked on it, and Arch's default jdk-openjdk is newer.
provides=('whsp')
conflicts=('whsp')
makedepends=('jdk25-openjdk')
source=("whsp-${pkgver}.tar.gz::https://github.com/whsp-dev/whsp/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('765bd8ed46b27a35a79c32d4112d494dbccba0687e8926c29c7d5316ac83eab9')

_gradle() {
  export JAVA_HOME=/usr/lib/jvm/java-25-openjdk
  export GRADLE_USER_HOME="${srcdir}/gradle-home"
  export KONAN_DATA_DIR="${srcdir}/konan"
  ./gradlew --no-daemon --console=plain "$@"
}

build() {
  cd "whsp-${pkgver}"
  _gradle :cli:linkReleaseExecutableLinuxX64 :cli:thirdPartyLicencesLinuxX64
}

check() {
  cd "whsp-${pkgver}"
  ./cli/build/bin/linuxX64/releaseExecutable/whsp.kexe --help > /dev/null
}

package() {
  cd "whsp-${pkgver}"
  install -Dm755 cli/build/bin/linuxX64/releaseExecutable/whsp.kexe "${pkgdir}/usr/bin/whsp"
  # whsp's licence, and those of the libraries the binary includes (Kotlin's, OpenSSL, curl, nghttp2), written by the build.
  install -Dm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" LICENSE cli/build/licences/linuxX64/THIRD-PARTY-LICENCES.txt
}

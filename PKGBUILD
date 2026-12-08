# The whsp command-line client, built from source. The prebuilt package is `whsp-cli-bin`; whsp-server is never packaged.
#
# The build downloads what Gradle needs (Gradle itself, the Kotlin/Native compiler and its LLVM toolchain, Maven
# dependencies), about 2 GB on disk. It all goes under $srcdir, never ~/.gradle or ~/.konan, and none of it is installed.

pkgname=whsp-cli
pkgver=1.2.0
pkgrel=2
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
# The v1.2.0 tag predates three Linux fixes that the release's own binaries carry (whsp 9cb82dd, 0792648): without them the
# binary asks for libcrypt.so.1, can't connect where openssl.cnf has Fedora's crypto policies, and can't find the
# certificates where they aren't in Debian's place.
source=("whsp-${pkgver}.tar.gz::https://github.com/whsp-dev/whsp/archive/refs/tags/v${pkgver}.tar.gz"
        'link-only-used-libraries.patch'
        'skip-system-openssl-cnf.patch'
        'read-system-certificates.patch')
sha256sums=('528d545a0716e9e7f89e07c06470ca2d63bcee3094bee9f42a37b5783180333e'
            '130891675d8be3b62c005aaf1d31e17d1bf2879ef823c5f98e7954ac85736f71'
            '378675714c2ae58a60b6944bf1587d11dc2d564b74db5f36f21c5b9f9c5d5b1c'
            'b39211c2a27743ce8bf57cab26d7175a1f23c01df7cf96db7945c055a0df5944')

_gradle() {
  export JAVA_HOME=/usr/lib/jvm/java-25-openjdk
  export GRADLE_USER_HOME="${srcdir}/gradle-home"
  export KONAN_DATA_DIR="${srcdir}/konan"
  ./gradlew --no-daemon --console=plain "$@"
}

prepare() {
  cd "whsp-${pkgver}"
  patch -Np1 -i "${srcdir}/link-only-used-libraries.patch"
  patch -Np1 -i "${srcdir}/skip-system-openssl-cnf.patch"
  patch -Np1 -i "${srcdir}/read-system-certificates.patch"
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

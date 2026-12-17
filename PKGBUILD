# Please report maintenance problems to the project GitHub issue tracker
#   i.e. https://github.com/Student-Team-Projects/email-client/issues

# Published to the AUR by .github/workflows/aur-release.yml when a PR labelled
# release:patch/minor/major is merged into `main`. pkgver and sha256sums are
# filled in by the workflow (pkgver is the new version tag), so do not edit them.

pkgname=email-client
pkgver=2.4.0
pkgrel=1
pkgdesc="A CLI email client for Arch Linux"
arch=('x86_64')
url="https://github.com/Student-Team-Projects/email-client"
license=('GPL3')

# Runtime Dependencies
depends=(
  'gcc-libs'
  'openssl'
  'icu'
  'gnutls'
  'ncurses'
  'gpm'
  'libffi'
  'sqlite'
  'libxml2'
  'libsecret'

  # AUR – skips having to install it by hand just for us
  'vmime'
)

# Build Dependencies (git: CMake fetches the bundled libraries with it)
makedepends=(
  'cmake'
  'git'
  'pkgconf'
)

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/Student-Team-Projects/Email-Client/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('b6f5c27384c8fd7e137ffd34543fa74bd973b95c8b7c62e23bedd15c434a7c8f')

build() {
  cmake -S "Email-Client-${pkgver}" -B build \
    -DCMAKE_BUILD_TYPE=Release \
    -DEXTERNAL_SQLITE=ON \
    -DEXTERNAL_LIBXML2=ON \
    -DEXTERNAL_VMIME=ON
  cmake --build build --parallel "$(nproc)"
}

package() {
  install -Dm755 build/email_client "$pkgdir/usr/bin/email_client"
}

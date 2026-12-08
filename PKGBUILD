pkgname=baml-bin
pkgver=0.4.2
pkgrel=1
pkgdesc="BAML wrapper - toolchain manager and launcher (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/BoundaryML/baml"
license=('Apache-2.0')
# Stripping rewrites the executable and destroys the packed BAML payload.
options=('!strip')
provides=('baml')
conflicts=('baml')

source_x86_64=("https://github.com/BoundaryML/baml/releases/download/baml-wrapper-0.4.2/baml-wrapper-no-self-update-0.4.2-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("https://github.com/BoundaryML/baml/releases/download/baml-wrapper-0.4.2/baml-wrapper-no-self-update-0.4.2-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('8929a09af73f3f7bdc9acdeee756de2103552adbabaecaf75a2fad991e86616e')
sha256sums_aarch64=('187515948e58ebbe0cd1951b77016cebc9c416960a0d729bbda62e76ea5f06b8')

package() {
    install -Dm755 bin/baml "$pkgdir/usr/bin/baml"
}

pkgname=baml-bin
pkgver=0.4.1
pkgrel=1
pkgdesc="BAML wrapper - toolchain manager and launcher (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/BoundaryML/baml"
license=('Apache-2.0')
# Stripping rewrites the executable and destroys the packed BAML payload.
options=('!strip')
provides=('baml')
conflicts=('baml')

source_x86_64=("https://github.com/BoundaryML/baml/releases/download/baml-wrapper-0.4.1/baml-wrapper-no-self-update-0.4.1-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("https://github.com/BoundaryML/baml/releases/download/baml-wrapper-0.4.1/baml-wrapper-no-self-update-0.4.1-aarch64-unknown-linux-gnu.tar.gz")
sha256sums_x86_64=('9797273129aa6524680b7d18cf5b71d173ea997ca6d39c01409d9937a63d17d7')
sha256sums_aarch64=('bd67461416598a4e3d9530bf249f651191dbefd03644b9b15dfccbed6329a7dc')

package() {
    install -Dm755 bin/baml "$pkgdir/usr/bin/baml"
}

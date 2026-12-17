# Maintainer: czyt <czytcn@gmail.com>

pkgname=deskdrive-bin
pkgver=0.2.0
pkgrel=1
pkgdesc="Native Rust real-time voice and vision desktop control agent"
arch=('x86_64' 'aarch64')
url="https://github.com/lymvista/DeskDive"
license=('Apache-2.0' 'MIT')
depends=('gcc-libs' 'glibc')
optdepends=(
  'alsa-utils: microphone capture and playback for voice sessions'
  'grim: native Wayland screen capture on wlroots compositors'
  'spectacle: KDE Plasma native Wayland capture fallback'
  'nvidia-utils: detect NVIDIA local worker capability'
)
provides=('deskdive')
conflicts=('deskdive' 'deskdive-git')
options=('!strip' '!debug')

_releases_url="https://github.com/lymvista/DeskDive/releases/download/v${pkgver}"
source=(
  "LICENSE-APACHE-${pkgver}::https://raw.githubusercontent.com/lymvista/DeskDive/v${pkgver}/LICENSE-APACHE"
  "LICENSE-MIT-${pkgver}::https://raw.githubusercontent.com/lymvista/DeskDive/v${pkgver}/LICENSE-MIT"
  "NOTICE-${pkgver}::https://raw.githubusercontent.com/lymvista/DeskDive/v${pkgver}/NOTICE"
)
source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz::${_releases_url}/deskdive-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz::${_releases_url}/deskdive-aarch64-unknown-linux-gnu.tar.gz")
sha256sums=('c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4'
            '40f8dcde58755f5701edbca55b9c717905700e0b8347bd7295a3dd999c8f3b5a'
            '7ea5d1d0b3ac25ddf55c605c3dace201874804c5af8b8b5a3dc4f035e196fb6c')
sha256sums_x86_64=('d77d7b266f1df1806b992d9117a46d8fe3264861ad11ae7c17d39a49abf9e8d7')
sha256sums_aarch64=('3245ad8b6583a930811116f63da3852c9cdec711f7fb67c860182db898baf3db')

package() {
    install -Dm755 "${srcdir}/deskdive" "${pkgdir}/usr/bin/deskdive"

    install -Dm644 "${srcdir}/LICENSE-APACHE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-APACHE"
    install -Dm644 "${srcdir}/LICENSE-MIT-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE-MIT"
    install -Dm644 "${srcdir}/NOTICE-${pkgver}" \
        "${pkgdir}/usr/share/licenses/${pkgname}/NOTICE"
}

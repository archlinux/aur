# Maintainer: qxb3 <qxbthree@gmail.com>

pkgname=welp-bin
pkgver=1.4.1
pkgrel=1
pkgdesc="A very cool Wayland wallpaper daemon with shader transitions (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/qxb3/welp"
license=('MIT')
# The release tarballs link the distro's wayland/libffi and bundle shaderc,
# so no cargo/cmake/shaderc build dependencies are needed.
depends=('wayland' 'libffi' 'ffmpeg')
optdepends=(
  'mesa: GL backend'
  'vulkan-icd-loader: Vulkan backend'
)
provides=('welp')
conflicts=('welp')
# The prebuilt binary is already stripped; without this makepkg would still
# generate a welp-bin-debug split package whose welp.debug path collides with
# welp-debug from the source package.
options=(!debug)
source_x86_64=("https://github.com/qxb3/welp/releases/download/v$pkgver/welp-$pkgver-linux-x86_64.tar.gz")
source_aarch64=("https://github.com/qxb3/welp/releases/download/v$pkgver/welp-$pkgver-linux-aarch64.tar.gz")
sha256sums_x86_64=('18d0d5ce33dab855d2e89ab44d0c7095e254b7167c60e2f55152611a0a4c9f07')
sha256sums_aarch64=('d9aa6df1c5dd4ccd9e7763202953cb8b1b5727521fac2a3d058670038324bb23')

package() {
  local dir="welp-$pkgver-linux-$CARCH"
  install -Dm755 "$dir/bin/welp" "$pkgdir/usr/bin/welp"
  install -Dm644 "$dir/share/man/man1/welp.1" "$pkgdir/usr/share/man/man1/welp.1"
  install -Dm644 "$dir/share/systemd/user/welp.service" "$pkgdir/usr/lib/systemd/user/welp.service"
  install -Dm644 "$dir/LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$dir/README.md" "$pkgdir/usr/share/doc/$pkgname/README.md"

  # The upstream unit points at the /usr/local prefix used by `install` in the README.
  sed -i 's|/usr/local/bin/welp|/usr/bin/welp|' "$pkgdir/usr/lib/systemd/user/welp.service"
}

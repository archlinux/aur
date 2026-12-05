# Maintainer: Helg1980 <depositmail@rambler.ru>
pkgname=cine-encoder
pkgver=5.0.0
pkgrel=1
pkgdesc="Desktop video and audio encoder with batch processing and customizable presets"
arch=(x86_64)
url="https://github.com/CineEncoder/cine-encoder"
license=('GPL-3.0-or-later')
depends=('gtk3>=3.22' 'ffmpeg>=5.1' 'gstreamer>=1.10' 'gst-plugins-base' 'gst-plugins-good' 'gst-libav')
makedepends=('cmake>=3.16' 'ninja' 'pkgconf' 'gcc')
optdepends=('gst-plugins-bad: additional preview formats' 'gst-plugins-ugly: additional preview codecs' 'intel-media-driver: Intel hardware encoding' 'libva-intel-driver: older Intel GPUs')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
# Run updpkgsums against the release archive before publishing this recipe.
# To test a local commit before tagging it, run from the repository root:
#   pkgdir_tmp=$(mktemp -d)
#   cp packaging/linux/archlinux/PKGBUILD "$pkgdir_tmp/"
#   git archive --prefix=cine-encoder-5.0.0/ -o "$pkgdir_tmp/cine-encoder-5.0.0.tar.gz" HEAD
#   (cd "$pkgdir_tmp" && updpkgsums && makepkg -s)
sha256sums=('23fd05a2413e21074dd0da775deb88a645518836ceaf41a5fcc7f55d0d3b853f')

build() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  cmake -S . -B builddir/package -G Ninja -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_PREFIX=/usr -DBUILD_TESTING=OFF -DFFMPEG_ROOT=
  cmake --build builddir/package

}

package() {
  cd "${srcdir}/${pkgname}-${pkgver}"
  DESTDIR="$pkgdir" cmake --install builddir/package

  # install license
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
  # install documentation
  install -Dm644 docs/ABOUT -t "${pkgdir}/usr/share/doc/${pkgname}"

}

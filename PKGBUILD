# Maintainer: Phapoom Saksri <hello@mindhas403.dev>
pkgname=somtum-launcher-bin
pkgver=2.0.0
pkgrel=1
pkgdesc="Official launcher for somtum.fun (TumThai, TumThai!Next, osu!(stable) and legacy clients)"
arch=('x86_64' 'aarch64')
url="https://github.com/somtum-fun/somtum-launcher"
license=('MIT')
depends=('glibc' 'hicolor-icon-theme')
optdepends=(
  'vulkan-icd-loader: GPU-accelerated UI and TumThai Vulkan renderer'
  'libglvnd: OpenGL renderer support'
  'wayland: native Wayland support'
  'libx11: X11 / XWayland support'
  'pipewire-pulse: low-latency audio'
  'fuse2: running TumThai AppImage builds'
  'wine: running osu!(stable) and 2008-2015 legacy clients'
)
provides=('somtum-launcher')
conflicts=('somtum-launcher')
options=('!strip' '!debug')

_commit='b85617d9baf1067ce164628ffba6101ced36c0d5'
_raw="https://raw.githubusercontent.com/somtum-fun/somtum-launcher/${_commit}"

source=(
  "fun.somtum.Launcher.desktop::${_raw}/linux/packaging/fun.somtum.Launcher.desktop"
  "fun.somtum.TumThai.desktop::${_raw}/linux/packaging/fun.somtum.TumThai.desktop"
  "fun.somtum.Launcher.metainfo.xml::${_raw}/linux/packaging/fun.somtum.Launcher.metainfo.xml"
  "LICENSE::${_raw}/LICENSE"
  "somtum-launcher-48.png::${_raw}/linux/assets/somtum-launcher-48.png"
  "somtum-launcher-128.png::${_raw}/linux/assets/somtum-launcher-128.png"
  "somtum-launcher-256.png::${_raw}/linux/assets/somtum-launcher-256.png"
  "tumthai-48.png::${_raw}/linux/assets/tumthai-48.png"
  "tumthai-128.png::${_raw}/linux/assets/tumthai-128.png"
  "tumthai-256.png::${_raw}/linux/assets/tumthai-256.png"
)
source_x86_64=("somtum-${pkgver}-x86_64::https://dl.somtum.fun/launcher/somtum-linux-rs-${pkgver}-x86_64")
source_aarch64=("somtum-${pkgver}-aarch64::https://dl.somtum.fun/launcher/somtum-linux-rs-${pkgver}-aarch64")

sha256sums=(
  'a0dda15284bea1e0a739079420b88a89656615988ef9ba0038c5f306666b23fb'
  '9e0a5e3bd5673437a49c95ec2052f80c3f0a79b79bb4e86ab35002b41dcd111c'
  '2dae97d81075bcf3e8eb30de2a06232f7160613fe698da7a230b233e44bf96e7'
  'b6387b09798fe418701a1b05c9c35dab502daf965db47c539a3ff9d0f17cdeb5'
  'fe0f026f6e0655eb984afb1404cc56ae0ef2099e22ddb9af030b711a0a56b842'
  'cfb8f1c45f2fabbf1f178569ab35a019c459f2aba27b25c167b54e1f2f822f99'
  '61e8509824e35f0250b6ced1a8b953cedd22ece27bf9cb8d044c69fd2934959c'
  '8725a59bd0a0516ad2b114db0196fdce0668fbc6ec4fa429fbfe1259b1c487f2'
  '047debe2ec341f39d3d73fe9200b7c9e471ff39ddd182322677256e7f8d16e8d'
  '23e8a8fd0224b222fb2ca2ceae57325b589faf963ba822775bc2f58747f04186'
)
sha256sums_x86_64=('9ad0f65d0fde08cc7bfda5fad7c97fd9e800710b218a8f4368cd5b34d936592b')
sha256sums_aarch64=('57165fdc60cb6e961063da3ec159d8fa1c9c03a10bf1edd1ab09a9675757f808')

package() {
  install -Dm755 "${srcdir}/somtum-${pkgver}-${CARCH}" "${pkgdir}/usr/bin/somtum"
  ln -s /usr/bin/somtum "${pkgdir}/usr/bin/somtum-launcher"

  install -Dm644 "${srcdir}/fun.somtum.Launcher.desktop" \
    "${pkgdir}/usr/share/applications/fun.somtum.Launcher.desktop"
  install -Dm644 "${srcdir}/fun.somtum.TumThai.desktop" \
    "${pkgdir}/usr/share/applications/fun.somtum.TumThai.desktop"
  install -Dm644 "${srcdir}/fun.somtum.Launcher.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/fun.somtum.Launcher.metainfo.xml"

  for size in 48 128 256; do
    install -Dm644 "${srcdir}/somtum-launcher-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/somtum-launcher.png"
    install -Dm644 "${srcdir}/tumthai-${size}.png" \
      "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/tumthai.png"
  done

  install -Dm644 "${srcdir}/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

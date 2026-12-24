# Maintainer: lzsnyy <710080675@qq.com>
#
# Binary repack of the official VProxy Linux deb.
#
# VProxy is a Rust + egui proxy workstation: it collects subscriptions, probes
# nodes and drives several proxy cores (Mihomo / sing-box / VP-Core / Xray).
# The deb installs one self-contained binary to /usr/bin together with a
# desktop entry and hicolor icons; nothing lives under /opt and no file needs
# patching, so the payload is copied verbatim.
#
# The dependency list mirrors the deb's Depends. The EGL/GL, Wayland, XCB and
# XKB libraries are dlopen()ed by winit/wgpu at runtime, which is why ldd on
# the binary alone only reports glibc, libgcc and libm.
#
# Upstream ships no aarch64 glibc build (the aarch64 artifacts are OpenWrt
# ipk packages), so only x86_64 is packaged.

pkgname=vproxy-bin
pkgver=1.17.21
pkgrel=1
pkgdesc='Cross-platform proxy workstation: subscription collection, node probing and multi-core driving (Mihomo/sing-box/VP-Core/Xray)'
arch=('x86_64')
url='https://github.com/mateo-ki/vproxy'
license=('MIT')
depends=(
  'ca-certificates'
  'gcc-libs'
  'glibc'
  'libglvnd'
  'libxcb'
  'libxkbcommon'
  'wayland'
  'zlib'
)
optdepends=('noto-fonts-cjk: 中文界面字体')
provides=('vproxy' 'vpn-parser')
conflicts=('vproxy' 'vpn-parser')
options=('!strip' '!debug')
source=("vproxy_${pkgver}-1_amd64.deb::${url}/releases/download/v${pkgver}/vproxy_${pkgver}-1_amd64.deb")
noextract=("vproxy_${pkgver}-1_amd64.deb")
sha256sums=('ef062b64df4c1ed8fde75d796416d2ac8b6cf29315f3b9ea6bc1e519e1b2576e')

build() {
  rm -rf "${srcdir}/extract"
  install -dm755 "${srcdir}/extract"
  bsdtar -xf "${srcdir}/vproxy_${pkgver}-1_amd64.deb" -C "${srcdir}/extract"
  bsdtar -xf "${srcdir}/extract/data.tar.xz" -C "${srcdir}/extract"
}

package() {
  install -Dm755 "${srcdir}/extract/usr/bin/vproxy" \
    "${pkgdir}/usr/bin/vproxy"

  install -Dm644 "${srcdir}/extract/usr/share/applications/vproxy.desktop" \
    "${pkgdir}/usr/share/applications/vproxy.desktop"

  install -dm755 "${pkgdir}/usr/share/icons/hicolor"
  cp -a "${srcdir}/extract/usr/share/icons/hicolor/." \
    "${pkgdir}/usr/share/icons/hicolor/"

  install -Dm644 "${srcdir}/extract/usr/share/doc/vproxy/LICENSE" \
    "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
  install -Dm644 "${srcdir}/extract/usr/share/doc/vproxy/README.md" \
    "${pkgdir}/usr/share/doc/${pkgname}/README.md"
}

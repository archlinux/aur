# Maintainer: robertfoster

pkgname=orf-bin
_pkgname=orf
_appid=io.github.m0rf30.Orf
# renovate: datasource=github-releases depName=M0Rf30/orf
pkgver=0.1.3
pkgrel=1
pkgdesc="A Soulseek client: desktop app, command line and the orfd daemon with a slskd-compatible API (binary release)"
arch=(x86_64 aarch64)
url="https://github.com/M0Rf30/orf"
license=(GPL-3.0-or-later)
depends=(
  fontconfig
  glibc
  hicolor-icon-theme
  libgcc
  libgl
  libstdc++
  libxcb
  libxkbcommon
  libxkbcommon-x11
  wayland
)
optdepends=(
  'vulkan-icd-loader: GPU accelerated rendering'
  'libsecret: saved credentials'
)
provides=("${_pkgname}" orfd)
conflicts=("${_pkgname}" "${_pkgname}-git")
options=(!strip !debug)
source_x86_64=("${url}/releases/download/${pkgver}/orf-${pkgver}-x86_64-unknown-linux-gnu.tar.gz")
source_aarch64=("${url}/releases/download/${pkgver}/orf-${pkgver}-aarch64-unknown-linux-gnu.tar.gz")
# 0.1.2 is the first release whose tarball ships resources/ (desktop file, icons, systemd units).
# The sums below are placeholders until that release is published: run `updpkgsums` then.
sha256sums_x86_64=('ddc573b4372e9a1aaa2e5ea4dd1019fcd2d59388e8c72df60fbf65fab98b54be')
sha256sums_aarch64=('bbbe4e8687f61d2fd639cdf1c05804217648d860d58dcd99c78074e31d6e55ea')

package() {
  cd "${_pkgname}-${pkgver}-${CARCH}-unknown-linux-gnu"

  install -Dm755 orf "${pkgdir}/usr/bin/orf"
  install -Dm755 orfd "${pkgdir}/usr/bin/orfd"
  install -Dm644 "resources/${_appid}.desktop" \
    "${pkgdir}/usr/share/applications/${_appid}.desktop"
  install -Dm644 "resources/${_appid}.metainfo.xml" \
    "${pkgdir}/usr/share/metainfo/${_appid}.metainfo.xml"
  install -Dm644 "resources/icons/hicolor/scalable/apps/${_appid}.svg" \
    "${pkgdir}/usr/share/icons/hicolor/scalable/apps/${_appid}.svg"
  install -Dm644 "resources/icons/hicolor/symbolic/apps/${_appid}-symbolic.svg" \
    "${pkgdir}/usr/share/icons/hicolor/symbolic/apps/${_appid}-symbolic.svg"
  install -Dm644 resources/systemd/orfd.service \
    "${pkgdir}/usr/lib/systemd/system/orfd.service"
  install -Dm644 resources/systemd/orfd.user.service \
    "${pkgdir}/usr/lib/systemd/user/orfd.service"
  install -Dm644 resources/sysusers.d/orfd.conf \
    "${pkgdir}/usr/lib/sysusers.d/orfd.conf"
  install -Dm644 README.md "${pkgdir}/usr/share/doc/${pkgname}/README.md"
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

# Maintainer: Supernoxus <Snowflakes at gmx dot at>

_pkgname='vrc-video-cacher'
pkgname="${_pkgname}-bin"
pkgdesc='Local video cacher that fixes bot detection errors in VRChat Youtube Videos'
pkgver='2026.11.1'
pkgrel='1'
arch=('x86_64')
url='https://github.com/EllyVR/VRCVideoCacher'
depends=("dotnet-runtime-10.0")
conflicts=("${_pkgname}")
provides=("${_pkgname}")
source=("https://github.com/EllyVR/VRCVideoCacher/releases/download/${pkgver}/VRCVideoCacher"
  "vrc-video-cacher.desktop")
sha256sums=('4dce3ab213b98f99b5204e3d6e73993e3764d191a72a927c22f8e4750213a8cb'
  '153e067792a857e4b76e4b99774ff6fb302a665ebc077c94173bce4d1e04f465')
options=('!strip')

package() {
  install -Dm 755 VRCVideoCacher "$pkgdir/usr/bin/VRCVideoCacher"
  install -Dm 644 "${srcdir}/vrc-video-cacher.desktop" "${pkgdir}/usr/share/applications/vrc-video-cacher.desktop"
}

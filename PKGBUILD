# Maintainer: eltonff <eltonfabricio10@gmail.com>
# BigTube — Universal Multimedia Downloader (Rust port: GTK4/libadwaita + libmpv).
# Prebuilt binary package: the binaries are compiled once in CI and published as
# a GitHub Release asset, so installing does NOT compile anything on the user's
# machine.
pkgname=bigtube-bin
_pkgname=bigtube
pkgver=2.5.20
pkgrel=1
pkgdesc="Universal Multimedia Downloader (GTK4/libadwaita + libmpv)"
arch=('x86_64')
url="https://github.com/eltonfabricio10/bigtube"
license=('MIT')
# No yt-dlp dependency: the app downloads and updates its own copy in
# ~/.local/share/bigtube/bin, which stays newer than the distro's.
depends=('gtk4' 'libadwaita' 'mpv' 'ffmpeg')
optdepends=('aria2: faster multi-connection downloads'
            'intel-media-driver: hardware video decode on Intel Gen9+ GPUs'
            'libva-intel-driver: hardware video decode on older Intel GPUs'
            'libva-mesa-driver: hardware video decode on AMD/other GPUs')
provides=('bigtube')
conflicts=('bigtube' 'bigtube-rs')
# Prebuilt tarball published by the release workflow (layout rooted at usr/).
source=("bigtube-${pkgver}-x86_64.tar.gz::${url}/releases/download/v${pkgver}/bigtube-${pkgver}-x86_64.tar.gz")
sha256sums=('de591dbd8b72f28364d2f0ef4c873633232c5fedaf2cb36be8f4420df3945cfe')

package() {
  # The tarball already mirrors the install layout (usr/bin, usr/share, ...).
  cp -a "${srcdir}/usr" "${pkgdir}/usr"
}

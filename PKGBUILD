# Maintainer: realazizk <https://github.com/realazizk>
# The release package, built and attested by GitHub Actions; verify it with:
#   gh attestation verify omastation-$pkgver-$_rel-x86_64.pkg.tar.zst -R realazizk/omastation

pkgname=omastation-bin
_pkgname=omastation
pkgver=0.1.1
_rel=1
pkgrel=1
pkgdesc="RDP server for your Hyprland desktop"
arch=(x86_64)
url="https://github.com/realazizk/omastation"
license=(MIT)
depends=(binutils fuse3 gcc gsm hyprland jq libfdk-aac libpipewire libva libxkbcommon mesa openssl opus pam pkgconf vulkan-icd-loader)
optdepends=('openh264: H.264 in software without a VA-API GPU (NVIDIA, virtual machines)'
            'pipewire: audio to the client, the client microphone as a source (with wireplumber)'
            'ufw: firewall profile for port 3389 (TCP and UDP)')
provides=("$_pkgname=$pkgver")
conflicts=("$_pkgname")
backup=(etc/ufw/applications.d/omastation)
options=(!debug !strip)
install=$pkgname.install
source=("$_pkgname-$pkgver-$_rel-x86_64.pkg.tar.zst::$url/releases/download/v$pkgver/$_pkgname-$pkgver-$_rel-x86_64.pkg.tar.zst")
noextract=("$_pkgname-$pkgver-$_rel-x86_64.pkg.tar.zst")
sha256sums=('8b2d4b1e37a1e5709a9c5d4da6be70262b6b370981a5ab472b0289b5dbdcc314')

package() {
  bsdtar -xf "$_pkgname-$pkgver-$_rel-x86_64.pkg.tar.zst" -C "$pkgdir" --exclude '.*'
  mv "$pkgdir/usr/share/licenses/$_pkgname" "$pkgdir/usr/share/licenses/$pkgname"
}

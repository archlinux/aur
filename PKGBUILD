# Maintainer: GearHead87 <57955583+GearHead87@users.noreply.github.com>
#
# Kept in https://github.com/GearHead87/Nitid (packaging/arch/aur/nitid-dlss-runtime). Same as nitid-setup-dlss, for
# all users and managed by pacman: NVIDIA's DLSS runtime libraries (super resolution, frame generation), downloaded
# from NVIDIA's DLSS SDK on GitHub into /usr/lib/nitid/dlss, where Nitid looks for them. Nitid does not include or
# redistribute them: they are NVIDIA software under the NVIDIA RTX SDKs license.

pkgname=nitid-dlss-runtime
pkgver=310.9.16
pkgrel=1
pkgdesc="NVIDIA DLSS runtime for Nitid's DLSS upscaling and DLSS frame generation (downloaded from NVIDIA)"
arch=(x86_64)
url='https://github.com/NVIDIA/DLSS'
license=(LicenseRef-NVIDIA-RTX-SDK)
depends=(nvidia-utils glibc)
options=(!strip !debug)  # NVIDIA's libraries, unchanged
_base=https://raw.githubusercontent.com/NVIDIA/DLSS/v$pkgver
source=("libnvidia-ngx-dlss.so.$pkgver::$_base/lib/Linux_x86_64/rel/libnvidia-ngx-dlss.so.$pkgver"
        "libnvidia-ngx-dlssg.so.$pkgver::$_base/lib/Linux_x86_64/rel/libnvidia-ngx-dlssg.so.$pkgver"
        "LICENSE-$pkgver.txt::$_base/LICENSE.txt")
sha256sums=('30982c937afed85c96b8d313323de9a650a2eec6de1bb0f714b21750f4ce98f6'
            '574839cae01c835de4d5845c36ca9cf75361f8160bd52397142c36a24e29e6f7'
            'd4216e39ebef5f9b50a6712ebb37beeb5379862a67733a9999c651f21592aaf0')

package() {
  local dest="$pkgdir/usr/lib/nitid/dlss"
  install -Dm755 -t "$dest" "libnvidia-ngx-dlss.so.$pkgver" "libnvidia-ngx-dlssg.so.$pkgver"
  echo "$pkgver" > "$dest/VERSION"
  install -Dm644 "LICENSE-$pkgver.txt" "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
}

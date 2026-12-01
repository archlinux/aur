# Maintainer: GearHead87 <57955583+GearHead87@users.noreply.github.com>
#
# Kept in https://github.com/GearHead87/Nitid (packaging/arch/aur/nitid-vfx-runtime). Same as nitid-setup-vfx, for
# all users and managed by pacman: NVIDIA's VFX runtime, downloaded from NVIDIA (pypi.nvidia.com, the nvidia-vfx
# package) and unpacked into /usr/lib/nitid/vfx, where Nitid looks for it. Nitid does not include or redistribute
# it: it is NVIDIA software under NVIDIA's license.

pkgname=nitid-vfx-runtime
pkgver=0.2.0.0
pkgrel=1
pkgdesc="NVIDIA VFX runtime for Nitid's AI upscaling and frame generation (downloaded from NVIDIA)"
arch=(x86_64)
url='https://pypi.nvidia.com/nvidia-vfx/'
license=(LicenseRef-NVIDIA-Software-License-Agreement)
depends=(nvidia-utils glibc libgcc libstdc++)
options=(!strip !debug)  # NVIDIA's libraries, unchanged
_wheel=nvidia_vfx-$pkgver-cp312-abi3-manylinux_2_27_x86_64.manylinux_2_28_x86_64.whl
source=("https://pypi.nvidia.com/nvidia-vfx/$_wheel")
noextract=("$_wheel")
sha256sums=('0252866a7b798a6f92c8543443d88f716e8c5bbc6a7ddd77a2754728dada9fa8')

package() {
  local dest="$pkgdir/usr/lib/nitid/vfx"
  install -d "$dest"
  # Only the libraries, in the wheel's layout: nvvfx/libs finds the CUDA libraries in nvidia_vfx.libs through RPATH
  bsdtar -xf "$_wheel" -C "$dest" nvvfx/libs nvidia_vfx.libs
  [ -f "$dest/nvvfx/libs/libVideoFX.so" ] || { echo "unexpected package contents" >&2; return 1; }
  echo "$pkgver" > "$dest/VERSION"

  # NVIDIA's license terms (from the wheel's metadata) and where they are published
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  bsdtar -xOf "$_wheel" "nvidia_vfx-$pkgver.dist-info/METADATA" > "$pkgdir/usr/share/licenses/$pkgname/METADATA"
  echo 'https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-software-license-agreement/' \
    > "$pkgdir/usr/share/licenses/$pkgname/LICENSE-URL"
}

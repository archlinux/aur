# Maintainer: Philip Hauser
# SPDX-License-Identifier: 0BSD
pkgname=apex-gp-bin
pkgver=0.12.7
pkgrel=1
pkgdesc='Open-wheel racing game with steering wheel force feedback'
arch=('x86_64')
url='https://apexgp.racing'
license=('LicenseRef-Apex-GP')
depends=(
  'glibc>=2.43'
  'vulkan-icd-loader' 'vulkan-driver'
  'wayland' 'libxkbcommon' 'libdecor'
  'libx11' 'libxcursor' 'libxext' 'libxi' 'libxinerama' 'libxrandr' 'libxrender'
  'libglvnd' 'alsa-lib' 'libpulse'
  'dbus' 'fontconfig' 'systemd-libs' 'hicolor-icon-theme'
)
makedepends=('imagemagick')
provides=("apex-gp=$pkgver")
conflicts=('apex-gp')
options=('!strip' '!debug')
_dist="ApexGP-${pkgver}-linux-x86_64"
source=("$url/dl/$_dist.tar.gz" 'apex-gp.desktop')
sha256sums=('4c88ad5f2a55930827216ed9fa2eb88c974fd8348667cf5208055eae6a0612c9'
            'd2f109fd04d30e24f10afd1691da0e7b6bac174d83de70bedb5cb77c15b66891')

build() {
  local size
  # the archive carries a 256x256 icon (apexgp.png); the smaller hicolor sizes are derived from it
  for size in 48 128; do
    magick "$_dist/apexgp.png" -resize "${size}x${size}" -strip "apex-gp-${size}.png"
  done
}

package() {
  local size
  install -Dm755 "$_dist/ApexGP.x86_64" "$pkgdir/opt/apex-gp/ApexGP.x86_64"
  install -Dm644 "$_dist/ApexGP.pck" "$pkgdir/opt/apex-gp/ApexGP.pck"
  install -d "$pkgdir/usr/bin"
  ln -s ../../opt/apex-gp/ApexGP.x86_64 "$pkgdir/usr/bin/apex-gp"

  install -Dm644 apex-gp.desktop -t "$pkgdir/usr/share/applications"
  install -Dm644 "$_dist/apexgp.png" "$pkgdir/usr/share/icons/hicolor/256x256/apps/apex-gp.png"
  for size in 48 128; do
    install -Dm644 "apex-gp-${size}.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/apex-gp.png"
  done

  install -Dm644 "$_dist/README.txt" -t "$pkgdir/usr/share/doc/$pkgname"
  # The 0.12.7 archive no longer carries LICENSE.txt: the game licence text the 0.12.5 package shipped is written here
  install -d "$pkgdir/usr/share/licenses/$pkgname"
  cat > "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt" <<'EOF'
Apex GP for Linux
Copyright (c) 2026 Philip Hauser. All rights reserved.

You may download, install and play the full Linux game free of charge.
Third-party components and assets are licensed by their respective authors.
Their credits and licence notices accompany this release in LICENSES/.
EOF
  chmod 644 "$pkgdir/usr/share/licenses/$pkgname/LICENSE.txt"
  install -Dm644 "$_dist"/LICENSES/* -t "$pkgdir/usr/share/licenses/$pkgname/LICENSES"
}

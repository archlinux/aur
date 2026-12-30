# Maintainer: Arash Mousavi <mousavi.arash@gmail.com>

pkgname=rexia-bin
pkgver=0.14.2
pkgrel=1
pkgdesc="Unofficial native Linux client for Rex, built on GPUI (prebuilt binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/hackrdotsh/rexia"
# upstream publishes no license
license=('LicenseRef-unknown')
depends=('fontconfig' 'glibc' 'hicolor-icon-theme' 'libgcc' 'libglvnd' 'libxcb'
         'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'wayland')
optdepends=('rex: local Rex server'
            'openssh: SSH hosts'
            'pipewire-audio: notification sounds'
            'libpulse: notification sounds (PulseAudio)'
            'polkit: binding privileged local ports')
provides=("rexia=$pkgver")
conflicts=('rexia')
options=('!strip' '!debug')
source_x86_64=("$url/releases/download/v$pkgver/rexia-$pkgver-1-x86_64.pkg.tar.zst")
source_aarch64=("$url/releases/download/v$pkgver/rexia-$pkgver-1-aarch64.pkg.tar.zst")
sha256sums_x86_64=('52b9e4e1739eb0d9c3ab9f49f4b9b581202cf3f2b5ddec6af96142631de08b2d')
sha256sums_aarch64=('dc875f5e08b37a572e4ce5e35edeb8f541377d55c45ec599512b15614718c387')

package() {
  # /usr/libexec/rexia-bind-port is hardcoded in the binary and its polkit policy, so it stays there.
  cp -a --no-preserve=ownership "$srcdir/usr" "$pkgdir/"

  # Disable the self-updater, which would pacman -U upstream's "rexia" package over this one.
  # Without the package-format marker, rexia only notifies about new releases.
  rm "$pkgdir/usr/share/rexia/package-format" \
     "$pkgdir/usr/libexec/rexia-install-update" \
     "$pkgdir/usr/share/polkit-1/actions/dev.hackr.rexia.install-update.policy"
}

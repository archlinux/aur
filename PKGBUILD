# Maintainer:  Daniel Graña <dangra at gmail dot com>

pkgname=mkinitcpio-tailscale
pkgver=2.11.0
pkgrel=1
pkgdesc="mkinitcpio hook to launch Tailscale on systemd or busybox based initramfs"
arch=("any")
url="https://github.com/dangra/mkinitcpio-tailscale"
license=("GPL-2.0-or-later")
# tailscale is needed at image build time: the install hook copies tailscaled
# into the image, and add_binary fails the build without it.
depends=("mkinitcpio" "tailscale")
optdepends=("jq: node key expiry checking in setup-initcpio-tailscale --check"
  "binutils: UKI inspection in setup-initcpio-tailscale --check"
  "tpm2-tss: sealing the node key and SSH host keys to the TPM")
install=mkinitcpio-tailscale.install
source=("initcpio-hooks-tailscale"
  "initcpio-install-tailscale"
  "setup-initcpio-tailscale"
  "libalpm-hook-tailscale"
  "libalpm-script-tailscale"
  "lib-presets.sh")
sha256sums=('93dd04cd57af082d62bf830fda3022dba2f9b32fa9787d21a9189afe5ec4f0e9'
            '776a5d3162239a52a19b601de1ba5f7d8f7e9dfd30ab5c0ff44483ba3ea0d274'
            '768ad043ed27eb8231a07c366ccdbac60990510d216c125babc08a9c5b008f6f'
            '2a68c473a701af5a33e538ac9b6533c1fac6e7191d093b0f8b878071f66d639f'
            'c0fcd27b3b30e454c970bef623148e1ff1face0bfe7a5c89c947b06407dc0498'
            '150f9f8b80ff22f38af633300ced64616c6d1dc1b891d6480f98a40f7633f1fe')

package() {
  install -m 644 -D "${srcdir}/initcpio-hooks-tailscale" "${pkgdir}/usr/lib/initcpio/hooks/tailscale"
  install -m 644 -D "${srcdir}/initcpio-install-tailscale" "${pkgdir}/usr/lib/initcpio/install/tailscale"
  install -m 755 -D "${srcdir}/setup-initcpio-tailscale" "${pkgdir}/usr/bin/setup-initcpio-tailscale"
  install -m 644 -D "${srcdir}/libalpm-hook-tailscale" "${pkgdir}/usr/share/libalpm/hooks/mkinitcpio-tailscale.hook"
  install -m 755 -D "${srcdir}/libalpm-script-tailscale" "${pkgdir}/usr/share/libalpm/scripts/mkinitcpio-tailscale"
  install -m 644 -D "${srcdir}/lib-presets.sh" "${pkgdir}/usr/lib/mkinitcpio-tailscale/presets.sh"
}

# Maintainer: czyt <czytcn@gmail.com>
pkgname=cromma-code-bin
pkgver=1.0.34
pkgrel=1
pkgdesc="The playful desktop terminal for Claude Code and Codex: watch agents work as a game and dispatch worker bees"
arch=('x86_64')
url="https://cromma.ai/code"
license=('LicenseRef-Proprietary')
depends=('curl' 'alsa-lib' 'libxkbcommon' 'libxkbcommon-x11' 'vulkan-icd-loader' 'mesa' 'gcc-libs' 'hicolor-icon-theme')
optdepends=('vulkan-radeon: AMD GPU support'
            'vulkan-intel: Intel GPU support'
            'nvidia-utils: NVIDIA GPU support')
provides=('crommacode')
conflicts=('crommacode')
options=('!strip' '!debug')

# Mutable updater feed: latest.json is overwritten in place on every release,
# so the deb URL has no version and makepkg must not reuse cached downloads.
source=("crommacode-${pkgver}.deb::https://dl.cromma.ai/code/artifacts/${pkgver}/CrommaCode-${pkgver}-linux-amd64.deb")
noextract=("crommacode-${pkgver}.deb")
sha256sums=('4c735612cf072f3ecde059edd2bfc04ff96a1004643b417f7d3a13243f0c0c9e')

package() {
    # Keep the upstream layout: binaries live in /opt/crommacode and
    # /usr/bin/crommacode is a symlink to the main GUI.
    bsdtar -xOf "${srcdir}/crommacode-${pkgver}.deb" 'data.tar.*' |
        bsdtar --no-same-owner -xf - -C "${pkgdir}"
}

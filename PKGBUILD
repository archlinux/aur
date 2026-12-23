# Contributor: vinfehring <vinfehring at gmail dot com>
# Contributor: Fhilipe Coelho <fhilipecoelho.dev@gmail.com>

# The AUR package hydra-launcher-bin. .github/workflows/aur.yml sets pkgver,
# pkgrel, _file and sha256sums to a stable release's deb and pushes this file
# with its .SRCINFO to the AUR; edit everything else here.

pkgname=hydra-launcher-bin
pkgver=5.0.4
pkgrel=1
_file=Hydra-Neo-5.0.4-b6b6f07-amd64.deb
pkgdesc="A gaming platform to manage your whole game library, from PC games to the classics"
arch=('x86_64')
url="https://hydralauncher.gg"
license=('LicenseRef-Apache-2.0-with-Commons-Clause')
provides=("${pkgname%-bin}")
conflicts=("${pkgname%-bin}")
# the deb's Depends (dpkg-shlibdeps), as Arch packages, plus Vulkan, which
# GPUI loads at run time: the loader and a driver (mesa's vulkan-radeon or
# vulkan-intel, nvidia-utils, ...)
depends=('alsa-lib'
         'dav1d'
         'fontconfig'
         'gcc-libs'
         'gdk-pixbuf2'
         'glib2'
         'glibc'
         'gtk3'
         'libpipewire'
         'libsoup3'
         'libva'
         'libvdpau'
         'libx11'
         'libxcb'
         'libxkbcommon'
         'libxkbcommon-x11'
         'openssl'
         'systemd-libs'
         'vulkan-driver'
         'vulkan-icd-loader'
         'webkit2gtk-4.1'
         'zlib')
optdepends=('python: run Windows games through UMU and Proton'
            'xdg-utils: open links and folders')
options=('!strip' '!debug')
source=("https://builds.hydralauncher.gg/neo/releases/${pkgver}/${_file}")
sha256sums=('2f69865fafbb4d83527e23199dad9bd5bc21c6ff5275f796e7e213b8104ec9f0')

package() {
    bsdtar -xf data.tar.xz -C "${pkgdir}" --no-same-permissions
    # the Electron app's command and executable, for scripts, shortcuts and
    # its login item (~/.config/autostart/Hydra.desktop), which still call them
    ln -s /opt/hydra-neo/hydra "${pkgdir}/usr/bin/hydralauncher"
    install -d "${pkgdir}/opt/Hydra"
    ln -s /opt/hydra-neo/hydra "${pkgdir}/opt/Hydra/hydralauncher"
    install -d "${pkgdir}/usr/share/licenses/${pkgname}"
    ln -s /opt/hydra-neo/LICENSE /opt/hydra-neo/NOTICE "${pkgdir}/usr/share/licenses/${pkgname}/"
}

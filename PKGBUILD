# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=rubylight-bin
pkgver=8.3.0
pkgrel=1
pkgdesc="Game streaming host for Nightjar, Moonlight and web browsers (upstream binary)"
arch=('x86_64')
url="https://github.com/RamazanKara/Rubylight"
license=('GPL-3.0-only')
# The same list as upstream's package, checked by pkg.sh.
depends=('glibc>=2.39' 'libcap' 'libdrm' 'libgcc' 'libpipewire' 'libstdc++' 'libva'
         'libxkbcommon' 'mesa' 'opus' 'pipewire-audio'
         'pipewire-session-manager' 'polkit' 'sqlite' 'systemd'
         'vulkan-icd-loader' 'wayland' 'xdg-utils')
optdepends=('intel-media-driver: hardware encoding on Intel graphics'
            'nvidia-utils: hardware encoding on NVIDIA graphics'
            'rtkit: realtime scheduling for media threads'
            'xdg-desktop-portal: screen capture through the desktop permission prompt'
            'libkscreen: display layout control on Plasma with X11'
            'sdl3: pairing PIN prompt on the host'
            'gamescope: private game displays, sound and input'
            'libei: input inside private Gamescope sessions'
            'xorg-xwayland: X11 games inside Gamescope and a Work desktop drawn by the graphics card'
            'bubblewrap: isolate the Work desktop'
            'xorg-server-xvfb: private Work display'
            'openbox: Work window manager'
            'dbus: private Work session bus'
            'xterm: Work terminal'
            'pipewire-pulse: Work audio and games using PulseAudio'
            'wireplumber: private Work audio sessions')
provides=("rubylight=${pkgver}")
conflicts=('rubylight')
options=('!strip' '!debug')
install="${pkgname}.install"
# The pacman package that upstream's install.sh installs on Arch. makepkg
# extracts it, only its usr/ is taken. Its post-install script comes from the
# tag and is run by our .install file.
source=("${url}/releases/download/v${pkgver}/rubylight-${pkgver}-linux-x86_64.pkg.tar.zst"
        "postinstall-${pkgver}.sh::https://raw.githubusercontent.com/RamazanKara/Rubylight/v${pkgver}/packaging/linux/postinstall.sh")
sha256sums=('f069da4cde364653b738da0fcb71604417d8dd694c6728baec9e4b662d990f2a' '54713be7bc365b79570b03cb2640ef1ad08adacdde6502af5b3971163565ce91')

package() {
  cp -a "$srcdir/usr" "$pkgdir/"
  install -Dm755 "postinstall-${pkgver}.sh" "$pkgdir/usr/lib/rubylight/postinstall"
  mv "$pkgdir/usr/share/licenses/rubylight" "$pkgdir/usr/share/licenses/$pkgname"

  # The updater in the console runs "pacman -U" with upstream's own package,
  # which conflicts with this one. Without these files Rubylight only tells
  # about a new version, like a copy built from source.
  rm "$pkgdir"/usr/lib/rubylight/{package,rubylight-update}
  rm -r "$pkgdir/usr/share/polkit-1"
  # the installer for the home folder on SteamOS
  rm "$pkgdir/usr/lib/rubylight/rubylight-home"
}

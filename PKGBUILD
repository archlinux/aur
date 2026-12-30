# Maintainer: Alex Alexander <alex.alexander@gmail.com>
#
# Unofficial: not made, checked or supported by Superwhisper (Super Ultra, Inc.).
# It downloads their release from their server and changes none of its files.

pkgname=superwhisper
pkgver=1.5.1
pkgrel=1
pkgdesc='Voice dictation into any app, with local or cloud speech recognition'
arch=('x86_64' 'aarch64')
url='https://superwhisper.com/linux'
license=('LicenseRef-Superwhisper')
depends=('at-spi2-core' 'cairo' 'curl' 'ffmpeg' 'fontconfig' 'gdk-pixbuf2' 'glib2' 'glibc'
         'graphene' 'gtk4' 'gtk4-layer-shell' 'hicolor-icon-theme' 'libgcc' 'libgomp'
         'libnotify' 'libpulse' 'librsvg' 'libstdc++' 'libxcb' 'libxkbcommon'
         'libxkbcommon-x11' 'opus' 'pango' 'pipewire-audio' 'pipewire-pulse' 'procps-ng'
         'python' 'python-cairo' 'python-gobject' 'vulkan-icd-loader' 'wayland'
         'wl-clipboard' 'wtype' 'xdg-utils')
makedepends=('minisign')
optdepends=('fcitx5: insert text through the input method instead of pasting'
            'libsecret: keep the account credential in the keyring'
            'vulkan-driver: run the local models on the GPU')
conflicts=('superwhisper-bin')
options=('!strip' '!debug')
install=$pkgname.install
source=('superwhisper.sh' 'superwhisper.service')
source_x86_64=("https://tux.superwhisper.com/x86_64/v$pkgver/superwhisper-omarchy-x86_64-$pkgver.tar.zst"{,.minisig})
source_aarch64=("https://tux.superwhisper.com/aarch64/v$pkgver/superwhisper-omarchy-aarch64-$pkgver.tar.zst"{,.minisig})
sha256sums=('f0b200382986df55423cb49b1db80b78f039c185d6313f0626c09919f4350eae'
            '84f51a880ce0d0b18baa22b84a4b4e84cae62ebe7409fd37eff8f020edce5d2d')
sha256sums_x86_64=('0a83a3de7d489c7eedb2cee0c22cb8eebc1e29fdb72d42370afeb8da710afbfe'
                   '1092d3c9860b51d55a04eada3b2c1f5f95b34a2a1c420002537b17deadb53c19')
sha256sums_aarch64=('090ebb9c3a1eff48eb2f5fd1657cb8b8d532469e4fed6d110f2646d3fb063147'
                    'a450217ab9d1f2c6205c8ab1d9909af09452b51ec5901d8426e9ed6044259e3c')

_bundle="superwhisper-omarchy-$CARCH-$pkgver"
# The release key that https://tux.superwhisper.com/install.sh carries.
_release_key='RWRmuTeuIEhSvCYQejUR+zzMNsfxAn7pr9iOZ2ZJ9U1/zJwfsqvhzATB'

prepare() {
  minisign -Vm "$_bundle.tar.zst" -P "$_release_key"
}

package() {
  local app="$pkgdir/opt/superwhisper" size
  cd "$_bundle"

  install -d "$pkgdir/opt" "$pkgdir/usr/share/applications"
  cp -R --preserve=mode,links,timestamps app "$app"
  install -Dm755 "$srcdir/superwhisper.sh" "$pkgdir/usr/bin/superwhisper"
  install -Dm644 "$srcdir/superwhisper.service" -t "$pkgdir/usr/lib/systemd/user"

  # The names and translations are upstream's; its installer adds the same keys around them.
  # The desktop portal finds the app by this file name, so it must stay the app ID.
  { printf '[Desktop Entry]\nType=Application\n'
    cat app/assets/desktop/launcher.ini
    printf '%s\n' 'Exec=superwhisper settings --window' 'Icon=superwhisper' 'Terminal=false' \
      'StartupWMClass=com.superwhisper.Superwhisper' 'Categories=Utility;Accessibility;'
  } > "$pkgdir/usr/share/applications/com.superwhisper.Superwhisper.desktop"
  { printf '[Desktop Entry]\nType=Application\n'
    cat app/assets/desktop/deeplink.ini
    printf '%s\n' 'Exec=superwhisper open-url %u' 'Icon=superwhisper' 'Terminal=false' \
      'NoDisplay=true' 'MimeType=x-scheme-handler/superwhisper;'
  } > "$pkgdir/usr/share/applications/superwhisper-url.desktop"

  for size in 16 32 64 128 256 512 1024; do
    install -Dm644 "app/assets/app-icon/$size.png" \
      "$pkgdir/usr/share/icons/hicolor/${size}x$size/apps/superwhisper.png"
  done
  install -Dm644 app/assets/linux-status/SuperwhisperTUI.ttf -t "$pkgdir/usr/share/fonts/superwhisper"

  install -d "$pkgdir/usr/share/gnome-shell/extensions" "$pkgdir/usr/share/fcitx5/addon"
  ln -s /opt/superwhisper/assets/gnome-extension/superwhisper@superwhisper.com \
    -t "$pkgdir/usr/share/gnome-shell/extensions"
  sed 's|@LIBRARY@|/opt/superwhisper/lib/fcitx5/libsuperwhisper-fcitx5|' \
    app/assets/fcitx5/superwhisper.conf.in > "$pkgdir/usr/share/fcitx5/addon/superwhisper.conf"

  install -Dm644 licenses/* -t "$pkgdir/usr/share/licenses/$pkgname"
}

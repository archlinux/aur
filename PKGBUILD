# Maintainer: Felitendo
# This PKGBUILD is updated automatically:
# https://github.com/Felitendo/PKGBUILDS

pkgname=filee-bin
pkgver=2.8.0
pkgrel=2
pkgdesc="Offline file converter for images, PDF, Office, HWP, video, audio, e-books and archives (upstream binary)"
arch=('x86_64' 'aarch64')
url="https://github.com/KnifeLemon/Filee"
license=('MIT')
# The bundle carries its own .NET runtime. These are the system libraries it
# still loads, as listed in upstream's INSTALL.txt.
depends=('glibc' 'libgcc' 'libstdc++' 'icu' 'openssl' 'krb5' 'zlib' 'fontconfig' 'freetype2'
         'libx11' 'libice' 'libsm' 'libxrandr' 'libxkbcommon' 'libxi' 'libxtst' 'libxt'
         'libinput' 'systemd-libs' 'wayland' 'hicolor-icon-theme')
# Filee cannot download LibreOffice and Ghostscript on Linux. The others it
# can download itself, but it uses a system copy when there is one.
optdepends=('libreoffice: Office documents'
            'ghostscript: PostScript and PDF compression'
            'ffmpeg: video and audio'
            'pandoc-cli: more document formats'
            'calibre: e-books'
            'noto-fonts-cjk: Korean, Chinese and Japanese text')
provides=('filee')
conflicts=('filee')
options=('!strip' '!debug')
install=filee-bin.install

source=("com.filee.app.desktop")
sha256sums=('7924b339c9845b737fc76dc5f779f6d4d63a606990fcccfa40052d4e5a46b596')

source_x86_64=("https://github.com/KnifeLemon/Filee/releases/download/v${pkgver}/Filee-${pkgver}-linux-x64.tar.gz")
sha256sums_x86_64=('9dd25a7445410beafb3291fba0f78d6dbe6a2928bb8ad8e5896aef557c83861c')

source_aarch64=("https://github.com/KnifeLemon/Filee/releases/download/v${pkgver}/Filee-${pkgver}-linux-arm64.tar.gz")
sha256sums_aarch64=('07d5f84207a7b66905fdac93166bb7598808ac68a73b730608e1e9a11466327c')

package() {
  local _dir="$srcdir/Filee-${pkgver}-linux-x64"
  [[ $CARCH == aarch64 ]] && _dir="$srcdir/Filee-${pkgver}-linux-arm64"

  # upstream's self-contained bundle, without its scripts that copy it into
  # the home directory. The filee.portable marker would make it keep its data
  # in the read-only /opt/filee/data, so it goes too, as in upstream's install.sh.
  install -d "$pkgdir/opt/filee"
  cp -a "$_dir/." "$pkgdir/opt/filee/"
  rm "$pkgdir/opt/filee/"{install,uninstall}.sh
  rm -rf "$pkgdir/opt/filee/"{filee.portable,data}

  # same command name as upstream's install.sh gives the CLI
  install -d "$pkgdir/usr/bin"
  ln -s /opt/filee/filee-cli "$pkgdir/usr/bin/filee"

  install -Dm644 "$srcdir/com.filee.app.desktop" -t "$pkgdir/usr/share/applications"
  install -Dm644 "$_dir/filee.png" "$pkgdir/usr/share/icons/hicolor/512x512/apps/filee.png"

  # KWin script for the experimental Wayland gesture, so Plasma users can
  # turn it on in System Settings
  install -d "$pkgdir/usr/share/kwin/scripts"
  cp -r "$_dir/kwin/filee-donut" "$pkgdir/usr/share/kwin/scripts/"

  # GNOME Shell extension for the same gesture on GNOME. The Hyprland rules
  # need no copy: they are in /opt/filee/hyprland already.
  install -d "$pkgdir/usr/share/gnome-shell/extensions"
  cp -r "$_dir/gnome/filee-donut@filee.sh" "$pkgdir/usr/share/gnome-shell/extensions/"

  install -Dm644 "$_dir/LICENSE" "$_dir/THIRD-PARTY-NOTICES.md" \
    -t "$pkgdir/usr/share/licenses/$pkgname"
}

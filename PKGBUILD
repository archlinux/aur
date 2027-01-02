# Maintainer: Ismet Togay <ismet.togay at gmail dot com>
# Contributor: robertfoster <morf3089 at gmail dot com>

pkgname=codenomad-bin
pkgver=2.2.0
pkgrel=2
pkgdesc='Native desktop client for the OpenCode AI coding agent'
arch=('x86_64' 'aarch64')
url='https://github.com/NeuralNomadsAI/CodeNomad'
# CodeNomad: MIT, highlights.wasm: Apache-2.0, Sonora: BSD-3-Clause, fonts: OFL-1.1
license=('MIT AND Apache-2.0 AND BSD-3-Clause AND OFL-1.1')
# fontconfig, libx11, libxcb, libxkbcommon{,-x11}, vulkan-icd-loader and wayland are
# loaded with dlopen(), so namcap cannot see that they are needed.
depends=(
  'cairo'
  'fontconfig'
  'gdk-pixbuf2'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libgcc'
  'libsoup3'
  'libx11'
  'libxcb'
  'libxkbcommon'
  'libxkbcommon-x11'
  'vulkan-icd-loader'
  'wayland'
  'webkit2gtk-4.1'
)
makedepends=(
  '7zip'
  'jq'
  'minisign'
)
optdepends=(
  'opencode>=2.6.7: coding agent that runs the sessions (can also be installed from the app)'
  'git: changes, commits and worktrees'
  'vulkan-driver: GPU-accelerated rendering'
  'xdg-desktop-portal: native file dialogs'
  'xdg-utils: open files and links in the default application'
  'libpulse: voice input and conversations via PulseAudio or PipeWire'
  'alsa-utils: voice input and conversations via ALSA'
  'ffmpeg: speech playback in all formats'
  'gst-plugins-good: video previews'
  'gst-libav: H.264 and AAC video previews'
)
provides=("codenomad=$pkgver")
conflicts=('codenomad')
options=('!strip' '!debug')
source=(
  "$pkgname-$pkgver-LICENSE::$url/raw/v$pkgver/LICENSE"
  "$pkgname-$pkgver-THIRD_PARTY_NOTICES.md::$url/raw/v$pkgver/THIRD_PARTY_NOTICES.md"
  "$pkgname-$pkgver.svg::$url/raw/v$pkgver/images/CodeNomad-Icon.svg"
  "$pkgname-$pkgver-manifest.json::$url/releases/download/v$pkgver/latest-rune.json"
  'inter-4.1-LICENSE.txt::https://github.com/rsms/inter/raw/v4.1/LICENSE.txt'
  'ibm-plex-6.4.0-LICENSE.txt::https://github.com/IBM/plex/raw/v6.4.0/LICENSE.txt'
  'codenomad.desktop'
)
source_x86_64=("$url/releases/download/v$pkgver/CodeNomad-linux-x64-$pkgver.AppImage")
source_aarch64=("$url/releases/download/v$pkgver/CodeNomad-linux-arm64-$pkgver.AppImage")
sha256sums=('8058eaf3e917768ea202d0b8e742d7b9b46d594ebbeaf478e589a77da3118990'
            'de8f58b3e6985476cfb01bf131491bab21c4fc347ce6097e3cf41a6732138068'
            'dd38a0009f67f969e35b78750140f2ca9b4499dd4fc4c0e4d95b81f194ce3a37'
            'fe42968ffc377ebfbe149a1b83608bbc5bb3c6374e6b64501c082e16179e5fbe'
            '262481e844521b326f5ecd053e59b98c8b2da78c8ee1bdbb6e8174305e54935a'
            '7e6b2818edbd8f6a01ae80641cc8f16a51080d08fb4e532be3a0b6f74adb07da'
            '73757e33f405d22b78f890a06adfcec0652165fa800615d64521470ca9cc7eb3')
sha256sums_x86_64=('4a67cde2abcef745b630e34356ff72e330058db2b47f445f2907d115f52316e5')
sha256sums_aarch64=('3af1e0948b58df2b78048bbd0ed4e032c1e7dd74a1a5c7053a9550145369a56a')

# Upstream's release key, as embedded in the application's own updater.
_minisign_key='RWS5VSvjKEGpN/XOB4A2EzradFCe2qlpO7blYKzSjwwj6edLkEZnsM6H'

prepare() {
  local appimage="CodeNomad-linux-x64-$pkgver.AppImage"
  [[ $CARCH == aarch64 ]] && appimage="CodeNomad-linux-arm64-$pkgver.AppImage"

  # makepkg only verifies PGP signatures. This is not in verify(), which also runs
  # where makedepends are not installed (makepkg --verifysource, AUR helpers, devtools).
  jq -er --arg target "linux-$CARCH-rune" '.platforms[$target].signature' \
    "$pkgname-$pkgver-manifest.json" | base64 -d > "$appimage.minisig"
  minisign -V -P "$_minisign_key" -x "$appimage.minisig" -m "$appimage"

  # Unpack without executing the AppImage.
  rm -rf AppDir
  7z x -y -bso0 -bsp0 -oAppDir "$appimage" usr/bin
}

package() {
  # The client looks for codenomad-rs and public/ next to its own resolved path.
  # Keep this location: "start at login" units written by the app hold its absolute path.
  install -d "$pkgdir/opt/$pkgname" "$pkgdir/usr/bin"
  cp -R AppDir/usr/bin/. "$pkgdir/opt/$pkgname/"
  ln -s "/opt/$pkgname/codenomad" "$pkgdir/usr/bin/codenomad"

  install -Dm644 codenomad.desktop -t "$pkgdir/usr/share/applications/"
  install -Dm644 "$pkgname-$pkgver.svg" \
    "$pkgdir/usr/share/icons/hicolor/scalable/apps/codenomad.svg"

  install -Dm644 "$pkgname-$pkgver-LICENSE" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$pkgname-$pkgver-THIRD_PARTY_NOTICES.md" \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
  install -Dm644 inter-4.1-LICENSE.txt "$pkgdir/usr/share/licenses/$pkgname/Inter-LICENSE.txt"
  install -Dm644 ibm-plex-6.4.0-LICENSE.txt \
    "$pkgdir/usr/share/licenses/$pkgname/IBM-Plex-LICENSE.txt"
}

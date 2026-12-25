# Maintainer: Ismet Togay <ismet.togay at gmail dot com>
# Contributor: robertfoster <morf3089 at gmail dot com>

pkgname=codenomad-bin
pkgver=2.1.0
pkgrel=1
pkgdesc='The AI Coding Cockpit for OpenCode (native Rust desktop app)'
arch=('x86_64')
url='https://github.com/NeuralNomadsAI/CodeNomad'
license=('MIT')
# Includes runtime-dlopen libraries not visible to DT_NEEDED; keep explicit despite namcap warnings.
depends=(
  'fontconfig'
  'libgcc'
  'glib2'
  'glibc'
  'gtk3'
  'hicolor-icon-theme'
  'libglvnd'
  'libsoup3'
  'libx11'
  'libxkbcommon'
  'libxkbcommon-x11'
  'wayland'
  'webkit2gtk-4.1'
)
optdepends=(
  'opencode>=2.6.7: OpenCode V2 CLI that drives the coding sessions'
  'git: repository and worktree features'
  'xdg-utils: open files and links with the desktop default handler'
  'alsa-lib: local voice capture via ALSA'
  'libpulse: local voice capture via PulseAudio/PipeWire'
  'ffmpeg: speech playback via ffplay'
)
provides=("codenomad=$pkgver")
conflicts=('codenomad' 'codenomad-git' 'codenomad-tauri-bin')
options=('!strip' '!debug')

_pkgname='CodeNomad'
_distname="${_pkgname}-linux-x64-${pkgver}.AppImage"

source=("codenomad.desktop"
        "${pkgname}.LICENSE::${url}/raw/v${pkgver}/LICENSE"
        "${pkgname}.THIRD_PARTY_NOTICES::${url}/raw/v${pkgver}/THIRD_PARTY_NOTICES.md"
        "${_distname}::${url}/releases/download/v${pkgver}/${_distname}")
noextract=("${_distname}")
b2sums=('eddf23500d3c7e9f3cb20f58b8347c38a565bff35a525d9003f72eb488834b971489ca92fc79ad576b159c01f51fbd3c23f6a9afc01a26ee7c85b71532539686'
        '1200e66eb498d10ee23b51c89c526716b1582bd0f0c7bcf45d78d4b4687e7e6d28002249e881e4c6c7e75d00775ce2bc2a32c4576e3fe51e8b5e09bc6de46920'
        '44663b80bcd1b8d54e3aa6b9eadf714bbff8c7499ce60d0ef4a5aef96b18df1f284cd52fdf16515c67be349a28d8e64428aa133b2b52b1b06739803278200bdc'
        'fc6cdb1966a20f69f856794f26cbdafe0f8ae1bd6d9ee6f063c154ce829fc9e0a83fe7e0416e247bc0f71d5c8536223cf2de5b1c20e9eb5e93cd71fae2bb0880')

package() {
  rm -rf "$srcdir/squashfs-root"
  (cd "$srcdir" && chmod +x "${_distname}" && "./${_distname}" --appimage-extract >/dev/null)

  install -d "$pkgdir/opt/$pkgname"
  cp -a "$srcdir/squashfs-root/usr/bin/." "$pkgdir/opt/$pkgname/"
  find "$pkgdir/opt/$pkgname" -type d -exec chmod 755 {} +
  find "$pkgdir/opt/$pkgname" -type f -exec chmod 644 {} +
  chmod 755 "$pkgdir/opt/$pkgname/codenomad" "$pkgdir/opt/$pkgname/codenomad-rs"

  install -d "$pkgdir/usr/bin"
  ln -s "/opt/$pkgname/codenomad" "$pkgdir/usr/bin/codenomad"

  install -Dm644 "$srcdir/codenomad.desktop" \
    "$pkgdir/usr/share/applications/codenomad.desktop"
  install -Dm644 "$srcdir/squashfs-root/codenomad.png" \
    "$pkgdir/usr/share/icons/hicolor/1024x1024/apps/codenomad.png"

  install -Dm644 "$srcdir/${pkgname}.LICENSE" \
    "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm644 "$srcdir/${pkgname}.THIRD_PARTY_NOTICES" \
    "$pkgdir/usr/share/licenses/$pkgname/THIRD_PARTY_NOTICES.md"
}

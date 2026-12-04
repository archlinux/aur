# Maintainer: TheMrAhmad <https://github.com/AtomicError>
pkgname=whisper-desktop-bin
pkgver=3.1.1
pkgrel=1
pkgdesc="High-performance native desktop studio for local speech-to-text, subtitle translation, and video hardsubbing"
arch=('x86_64' 'aarch64')
url="https://github.com/AtomicError/whisper-desktop"
license=('GPL-3.0-or-later')
depends=(
  'gtk3'
  'webkit2gtk-4.1'
  'hicolor-icon-theme'
  'glibc'
  'gcc-libs'
)
optdepends=(
  'vulkan-icd-loader: Vulkan GPU hardware acceleration'
  'intel-compute-runtime: Intel Iris Xe / Arc GPU OpenVINO acceleration'
  'libayatana-appindicator: System tray indicator support'
  'xdg-desktop-portal: Native desktop portal file and folder picker dialogs'
  'zenity: Fallback file and folder picker dialogs when xdg-desktop-portal is unavailable'
  'ffmpeg: System FFmpeg utilities (if configured to use system binary)'
)
provides=('whisper-desktop')
conflicts=('whisper-desktop' 'whisper-desktop-cuda' 'whisper-desktop-lite')
options=('!strip')

source=("LICENSE-v${pkgver}::https://raw.githubusercontent.com/AtomicError/whisper-desktop/v${pkgver}/LICENSE")
sha256sums=('37f60e97a2677fe8cc2ad83fd4576decb90675c0fe189598450677bf5820e53a')

source_x86_64=("https://github.com/AtomicError/whisper-desktop/releases/download/v${pkgver}/WhisperDesktop_${pkgver}_amd64.deb")
sha256sums_x86_64=('7446d61c8333d4f9d38c76d88c6d2086500f8125126f8314fd67515f827b0c62')

source_aarch64=("https://github.com/AtomicError/whisper-desktop/releases/download/v${pkgver}/WhisperDesktop_${pkgver}_arm64.deb")
sha256sums_aarch64=('9b64d143efa0c247b36bf23f22790be993bfffdb94d198abf5d09a902bda54fc')

package() {
  cd "$srcdir"

  # Extract the main data payload of the deb package into the Arch packaging directory
  if [ -f data.tar.zst ]; then
    bsdtar -xf data.tar.zst -C "$pkgdir/"
  elif [ -f data.tar.xz ]; then
    bsdtar -xf data.tar.xz -C "$pkgdir/"
  elif [ -f data.tar.gz ]; then
    bsdtar -xf data.tar.gz -C "$pkgdir/"
  else
    # Safe fallback if makepkg didn't automatically unpack the deb archive
    local _deb=(WhisperDesktop_"${pkgver}"_*.deb)
    bsdtar -xf "$srcdir/${_deb[0]}"
    bsdtar -xf data.tar.* -C "$pkgdir/"
  fi

  # Normalize FreeDesktop Desktop File ID to match GTK/Wayland app_id (com.whisper.desktop)
  if [ -f "$pkgdir/usr/share/applications/Whisper Desktop.desktop" ]; then
    mv "$pkgdir/usr/share/applications/Whisper Desktop.desktop" \
       "$pkgdir/usr/share/applications/com.whisper.desktop.desktop"
  fi

  # Ensure correct execution permissions on binaries and dynamic libraries
  chmod 755 "$pkgdir/usr/bin/whisper-desktop"
  if [ -d "$pkgdir/usr/lib/Whisper Desktop/resources" ]; then
    chmod -R 755 "$pkgdir/usr/lib/Whisper Desktop/resources"
  fi

  # Install upstream license
  install -Dm644 "$srcdir/LICENSE-v${pkgver}" "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

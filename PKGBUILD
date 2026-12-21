# Maintainer: CastSound Team <ci@castsound.app>
pkgname=castsound-bin
pkgver=1.0.43
pkgrel=1
pkgdesc="Turn your smartphone into complete PC peripherals (speaker, mic, webcam) with ultra-low latency"
arch=('x86_64' 'aarch64')
url="https://castsound.app"
license=('custom')
provides=('castsound')
conflicts=('castsound')
depends=('alsa-lib' 'gtk3' 'libpulse' 'pipewire' 'ffmpeg')
optdepends=(
  'pipewire-pulse: PulseAudio compatibility via PipeWire'
  'v4l2loopback-dkms: Virtual camera streaming support'
)
source=('.managed_by_aur')
sha256sums=('e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855')
source_x86_64=("CastSound-1.0.43-linux-x86_64.tar.gz::https://github.com/CastSound/CastSound-Desktop/releases/download/v${pkgver}/CastSound-1.0.43-linux-x86_64.tar.gz")
source_aarch64=("CastSound-1.0.43-linux-aarch64.tar.gz::https://github.com/CastSound/CastSound-Desktop/releases/download/v${pkgver}/CastSound-1.0.43-linux-aarch64.tar.gz")
sha256sums_x86_64=('870738589a8072e74d1db3842148d5616542474629542e0491f8820c017e0854')
sha256sums_aarch64=('a54277d7d4873b6fb15c545d671816e4e992303141ff87244fae558e23f43f12')

package() {
  cd "${srcdir}"

  install -Dm755 castsound "${pkgdir}/usr/bin/castsound"

  # USB cable streaming (AOA): udev ACL for Android phones (USB class 00).
  install -Dm644 99-castsound-usb.rules \
    "${pkgdir}/usr/lib/udev/rules.d/99-castsound-usb.rules"

  # The release archive is expected to ship the desktop entry as
  # com.devculi.castsound.desktop (Task 1.2). Fall back to the legacy name
  # castsound.desktop for local testing before that rename lands.
  if [[ -f com.devculi.castsound.desktop ]]; then
    install -Dm644 com.devculi.castsound.desktop \
      "${pkgdir}/usr/share/applications/com.devculi.castsound.desktop"
  elif [[ -f castsound.desktop ]]; then
    install -Dm644 castsound.desktop \
      "${pkgdir}/usr/share/applications/com.devculi.castsound.desktop"
  fi

  for size in 16 32 48 64 128 256 512; do
    if [[ -f icon-${size}.png ]]; then
      install -Dm644 "icon-${size}.png" \
        "${pkgdir}/usr/share/icons/hicolor/${size}x${size}/apps/com.devculi.castsound.png"
    fi
  done

  # LICENSE must be provided by the product owner (see
  # docs/plans/desktop-distribution-manual-steps.md). The build fails here
  # intentionally if it is missing, so the package is not published without it.
  install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"

  # Marker used by the desktop app to detect the AUR channel and disable the
  # built-in self-updater.
  install -Dm644 .managed_by_aur "${pkgdir}/usr/share/${pkgname}/.managed_by_aur"
}

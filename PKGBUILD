# Maintainer: Fovty <38868829+Fovty@users.noreply.github.com>
pkgname=hushmic-bin
_srcname=hushmic
pkgver=1.1.1
pkgrel=1
pkgdesc="Real-time microphone noise suppression as a virtual mic (DPDFNet via PipeWire) — prebuilt binary"
arch=('x86_64')
url="https://hushmic.org"
license=('MIT OR Apache-2.0')
# No 'onnxruntime': this package ships the ONNX Runtime the release was built
# and tested against under /usr/lib/hushmic/ (the source package links the
# system one instead). No rust/cargo/python either — nothing is compiled here.
# glibc, libgcc and libstdc++ back the prebuilt ELFs (Arch drops gcc-libs);
# pipewire* and wireplumber are invoked as subprocesses, so namcap cannot see
# them from the linkage alone.
# libopus is linked into the release binary.
depends=('pipewire' 'pipewire-pulse' 'wireplumber'
         'glibc' 'libgcc' 'libstdc++' 'hicolor-icon-theme')
# ffmpeg writes Save's formats (run as a program); without it Save writes
# FLAC and a video keeps its sound only.
optdepends=('ffmpeg: Save in the original format')
provides=("hushmic=$pkgver")
conflicts=('hushmic')
# Prebuilt payload: stripping it would only churn the binary and the 23 MB
# bundled ONNX Runtime, and debug extraction has no sources to point at.
options=('!strip' '!debug')
source=("https://github.com/Fovty/hushmic/releases/download/v$pkgver/hushmic-$pkgver-x86_64.tar.gz")
sha256sums=('a3e440742ed93418a85d143da29d00f9720fe09ed3cd9d6ba548f7521c6df96f')

package() {
  cd "$srcdir/hushmic-$pkgver-x86_64"

  install -Dm755 bin/hushmic "$pkgdir/usr/bin/hushmic"

  # The tray resolves these relative to the binary's install prefix
  # (/usr/bin/hushmic -> /usr), so the layout below must stay lib/ladspa,
  # lib/hushmic and share/hushmic — see Paths::resolve() in controller.rs.
  install -Dm644 lib/ladspa/libdpdfnet_ladspa.so \
    "$pkgdir/usr/lib/ladspa/libdpdfnet_ladspa.so"

  # cp -a, not install: libonnxruntime.so -> .so.1 -> .so.1.27.0 is a soname
  # symlink chain, and only the real file may be copied as a regular file.
  install -d -m755 "$pkgdir/usr/lib/hushmic"
  cp -a lib/hushmic/libonnxruntime.so* "$pkgdir/usr/lib/hushmic/"

  install -Dm644 share/hushmic/models/dpdfnet8_48khz_hr.onnx \
    "$pkgdir/usr/share/hushmic/models/dpdfnet8_48khz_hr.onnx"
  install -Dm644 share/hushmic/models/dpdfnet2_48khz_hr.onnx \
    "$pkgdir/usr/share/hushmic/models/dpdfnet2_48khz_hr.onnx"
  # Native engine weights, next to the models they belong to.
  install -Dm644 share/hushmic/models/dpdfnet8_48khz_hr.weights.f32 \
    "$pkgdir/usr/share/hushmic/models/dpdfnet8_48khz_hr.weights.f32"
  install -Dm644 share/hushmic/models/dpdfnet2_48khz_hr.weights.f32 \
    "$pkgdir/usr/share/hushmic/models/dpdfnet2_48khz_hr.weights.f32"

  install -Dm644 lib/systemd/user/hushmic.service \
    "$pkgdir/usr/lib/systemd/user/hushmic.service"
  install -Dm644 share/applications/hushmic.desktop \
    "$pkgdir/usr/share/applications/hushmic.desktop"
  install -Dm644 share/applications/hushmic-clean.desktop \
    "$pkgdir/usr/share/applications/hushmic-clean.desktop"

  # App icon (every size + scalable) + the tray status ladder (five SNI
  # names x eight sizes) + the monochrome -symbolic SVGs the desktop
  # recolors; a plain copy of the tree keeps every size, state and format
  # the release ships.
  find share/icons -type f \( -name '*.png' -o -name '*.svg' \) -print0 \
    | while IFS= read -r -d '' _icon; do
    install -Dm644 "$_icon" "$pkgdir/usr/$_icon"
  done

  install -Dm644 LICENSE-MIT "$pkgdir/usr/share/licenses/$pkgname/LICENSE-MIT"
  install -Dm644 LICENSE-APACHE "$pkgdir/usr/share/licenses/$pkgname/LICENSE-APACHE"
}

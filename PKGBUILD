# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-mediapy
pkgver=1.2.7
pkgrel=1
pkgdesc="Read, write and display images and videos in Python notebooks"
arch=('any')
url="https://github.com/google/mediapy"
license=('Apache-2.0')
depends=(python ipython python-matplotlib python-numpy python-pillow ffmpeg)
makedepends=(python-build python-installer python-wheel python-flit-core)
checkdepends=(python-absl python-pytest)
source=("$pkgname-$pkgver.tar.gz::https://github.com/google/mediapy/archive/refs/tags/v1.2.7.tar.gz")
sha256sums=('ace8bae7830aabf8e9c78afd3e6b895851b0672d02b7f682981e0da1bdfc5fd0')

prepare() {
  cd mediapy-1.2.7
  # The generic h264 encoder may select Rockchip hardware in ffmpeg-full.
  # Preserve explicitly named encoders, including hardware backends.
  sed -i 's/^              self\.codec,$/              "libx264" if self.codec == "h264" else self.codec,/' mediapy/__init__.py
  # FFmpeg 9 replaced -vsync with per-output -fps_mode.
  sed -i "/'-vsync',/{s/-vsync/-fps_mode/;n;s/'0'/'passthrough'/;}" mediapy/__init__.py
  # Pass homogeneous 16-bit grayscale videos directly to FFmpeg. Expanding
  # to RGB first loses precision during conversion to 10-bit YUV.
  sed -i '/^def write_video(/,/^  first_image, images = _peek_first(images)/ {
    /^  first_image, images = _peek_first(images)/i\  if isinstance(images, np.ndarray) and images.ndim == 3 and images.dtype == np.uint16:\n    kwargs.setdefault("input_format", "gray")
  }' mediapy/__init__.py
  # Use PEP 639 license metadata with Flit 4.
  sed -i -e 's/flit_core >=3.5,<4/flit_core >=4/' \
    -e 's/^license = .*/license = "Apache-2.0"/' \
    -e '/License :: OSI Approved/d' pyproject.toml
}

build() {
  cd mediapy-1.2.7
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" mediapy-1.2.7/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
import mediapy as media
import numpy as np
image = np.arange(192, dtype=np.uint8).reshape(8, 8, 3)
encoded = media.compress_image(image, fmt='png')
assert np.array_equal(media.decompress_image(encoded), image)
PY
  cd mediapy-1.2.7
  MPLBACKEND=Agg python -P -m pytest --import-mode=importlib mediapy_test.py
}

package() {
  cd mediapy-1.2.7
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}

# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-qwen-vl-utils
pkgver=0.0.14
pkgrel=1
pkgdesc="Image and video preprocessing for Qwen vision-language models"
arch=('any')
url="https://github.com/QwenLM/Qwen2-VL"
license=('Apache-2.0')
depends=(python python-requests python-pillow python-av python-packaging python-numpy python-pytorch python-torchvision)
makedepends=(python-build python-installer python-wheel python-hatchling)
_commit=96588727e44c78b25ba03ea03b8e12f7e64fd0da
source=("$pkgname-$_commit.tar.gz::$url/archive/$_commit.tar.gz")
sha256sums=('2d900139a41d5ba00871ab1be6ee0b473efc2a952354a9e7a619f988ce78caee')

build() {
  cd "Qwen3-VL-96588727e44c78b25ba03ea03b8e12f7e64fd0da/qwen-vl-utils"
  python -m build --wheel --no-isolation
}

check() {
  local site="$srcdir/check/usr/lib/python$(python -c 'import sys; print("%d.%d" % sys.version_info[:2])')/site-packages"
  python -m installer --destdir="$srcdir/check" "Qwen3-VL-96588727e44c78b25ba03ea03b8e12f7e64fd0da/qwen-vl-utils"/dist/*.whl
  export PYTHONPATH="$site"
  python -P - <<'PY'
from PIL import Image
from qwen_vl_utils import process_vision_info, smart_resize
import torch
image = Image.new('RGB', (112, 84), 'red')
messages = [{'role':'user', 'content':[{'type':'image', 'image':image}]}]
images, videos = process_vision_info(messages)
assert videos is None and len(images) == 1
assert images[0].getpixel((0, 0)) == (255, 0, 0)
assert smart_resize(84, 112, 28) == (84, 112)
messages[0]['content'] = [{'type':'video', 'video':[image] * 4}]
images, videos = process_vision_info(messages)
assert images is None and len(videos) == 1
assert isinstance(videos[0], torch.Tensor) and videos[0].shape[:2] == (4, 3)
PY
}

package() {
  cd "Qwen3-VL-96588727e44c78b25ba03ea03b8e12f7e64fd0da/qwen-vl-utils"
  python -m installer --destdir="$pkgdir" dist/*.whl
}

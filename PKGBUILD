# Maintainer: aliu <aaronliu 0 1 3 0  gmail com>
# Contributor: pikl <me@pikl.uk>
# Contributor: CountMurphy (sarif)
pkgname=immich-machine-learning
pkgver=4.0.0
pkgrel=1
_model_commit=0de5234e6cc35ebc24edf6251e151df784559cb9
pkgdesc="Machine learning server for the Immich photo management system"
arch=(any)
license=('AGPL-3.0-only')
url='https://github.com/immich-app/immich/tree/main/machine-learning'
depends=('python>=3.11' # 'python<4' not recommended by python
	'python-onnxruntime<2'
	'python-aiocache<1.0'
	'python-fastapi<1.0'
	'gunicorn'
	'python-huggingface-hub'
	'python-numpy>=2.4.0'
	'python-onnx>=1.22.0'
	'python-onnx-ir'
	'python-onnxscript'
	'python-opencv<6.0'
	'python-orjson'
	'python-pillow' # main repos have 13. 13 has no breaking changes that effect immich. Please comment if you encounter bugs
	'python-pydantic<3'
	'python-pydantic-settings<3'
	'python-python-multipart<1.0'
	'python-rich'
	'python-safetensors'
	'python-tokenizers<1.0'
	'uvicorn<1.0'
	'python-rapidocr'
	'python-pillow-jpegxl-plugin'
)
makedepends=('python-build' 'python-installer' 'python-wheel' 'python-hatchling')
checkdepends=('python-httpx' 'python-pytest' 'python-pytest-asyncio' 'python-pytest-cov' 'python-pytest-mock')
optdepends=(
	'libva-mesa-driver: GPU acceleration'
	'mesa-utils: GPU acceleration'
	'vulkan-driver: Vulkan support'
	'intel-compute-runtime: OpenCL support'
	'intel-media-driver: HW acceleration'
	'immich-server: Photo management system dependent on this'
)
source=("immich-${pkgver}.tar.gz::https://github.com/immich-app/immich/archive/refs/tags/v${pkgver}.tar.gz"
	"ml-models-${_model_commit}.tar.gz::https://github.com/immich-app/ml-models/archive/${_model_commit}.tar.gz"
	'immich-machine-learning.service'
	'opencv.patch')
b2sums=('536d2d7e55e245defb4d340c3ea097643708a7500347d8db68fda9dd3ade880e4763ec86bf966a40e977ae1b9932fc9dcae4c704208eb13f2d3dfaccaa1be531'
        '58b080e09a75640511779fcc0c64aaa3c58879ee0557ee39e191045127645da25d4f72418d8d168f9da18a84228a265bf5cc76b4323e0260b5e134b27b65d02f'
        '2097cfbe79d07d32f696be0ec4998f987976cd3031ad5f693e84619a5da758c78a4a25171eb983b08a9b9ab567159e9be51f56226ad66ab0ea0c01d4d167d2f6'
        '2c18901487a3f279b0bfa19f875c6def44386bc0fdb283990ca4e9b86a928ca085093db6ff1f1833be3c93b3ae99e91044a6196a88d456d1698d2ed7f7be0481')

prepare() {
	cd "${srcdir}/immich-${pkgver}/machine-learning"
	patch -p1 < "${srcdir}/opencv.patch"
}

build() {
	# from: ENV and RUN commands in machine-learning/Dockerfile
	#   * later ENV commands picked up in systemd service files
	cd "${srcdir}/ml-models-${_model_commit}"
	python -m build --wheel --no-isolation

	cd "${srcdir}/immich-${pkgver}/machine-learning"
	python -m build --wheel --no-isolation
}

check() {
	cd "${srcdir}/immich-${pkgver}/machine-learning"
	python -m installer --overwrite-existing --destdir="${srcdir}/check" "${srcdir}/ml-models-${_model_commit}"/dist/*.whl
	PYTHONPATH="${srcdir}/check$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')" pytest
}

package() {
   cd "${srcdir}/ml-models-${_model_commit}"
   python -m installer --destdir="${pkgdir}" dist/*.whl

   cd "${srcdir}/immich-${pkgver}/machine-learning"
   python -m installer --destdir="${pkgdir}" dist/*.whl

   cd "${srcdir}"
   install -Dm644 immich-machine-learning.service "${pkgdir}/usr/lib/systemd/system/immich-machine-learning.service"
}

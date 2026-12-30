# Maintainer: Smoolak <smoolak@gmail.com>
# Contributor: Daniel Bershatsky <bepshatsky@yandex.ru>
# Contributor: @xiota
# Contributor: Alexander F. Rødseth <xyproto@archlinux.org>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=diffusers
pkgname=python-$_name
pkgver=0.44.0
pkgrel=2
pkgdesc='Pretrained diffusion models for image and audio generation in PyTorch'
arch=('any')
url="https://github.com/huggingface/$_name"
license=('Apache-2.0')
groups=('huggingface')
depends=('python'
         'python-filelock'
         'python-huggingface-hub'
         'python-numpy'
         'python-regex'
         'python-requests'
         'python-safetensors'
         'python-pillow')
makedepends=('python-setuptools'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-pytest-xdist'
              'python-scipy'
              'python-torchsde'
              'python-torchvision'
              'python-transformers'
              'python-accelerate'
              'python-pytorch')
optdepends=('python-accelerate: training'
            'python-datasets: training'
            'python-protobuf: training'
            'tensorboard: training'
            'python-jinja: training'
            'python-peft: training'
            'python-timm: training'

            'python-pytorch: torch'
            'python-accelerate: torch'

            'python-bitsandbytes: bitsandbytes'
            'python-accelerate: bitsandbytes'

            'python-gguf: gguf'
            'python-accelerate: gguf'

            'python-comfy-kitchen: comfy'
            'python-accelerate: comfy'

            'python-optimum-quanto: optimum_quanto'
            'python-accelerate: optimum_quanto'

            'python-torchao: torchao'
            'python-accelerate: torchao'

            'python-nvidia-modelopt: nvidia_modelopt'
            'python-accelerate: nvidia_modelopt'
            'python-datasets: nvidia_modelopt'
            'python-deepspeed: nvidia_modelopt'
            'python-httpx: nvidia_modelopt'
            'python-nltk: nvidia_modelopt'
            'python-peft: nvidia_modelopt'
            'python-sentencepiece: nvidia_modelopt'
            'python-tiktoken: nvidia_modelopt'
            'python-transformers: nvidia_modelopt'
            'python-wonderwords: nvidia_modelopt'

            'python-sdnq: sdnq'

            'python-entropack: entropack'
            'python-accelerate: entropack'

            'python-flashpack: flashpack'

            'python-fastapi: serve'
            'uvicorn: serve')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "flex-attention-cpu.patch")
sha256sums=('8094ae9e763e086b0a2fe7f5a82b019001aec988868fbc11973484bcc1666437'
            'cee55f0eb0b1440433547cbadeea0480c3997d16434c9ccae6e62828e96bc030')

prepare() {
  cd "$_name-$pkgver"
  # python-pytorch 2.16 rejects flex_attention inputs that require gradients on CPU, where it also needs over 13 GiB in the tests: use scaled_dot_product_attention there
  patch -Np1 -i ../flex-attention-cpu.patch
  # 1e-8 is below float32 precision, so OpenBLAS finds the covariance matrix not positive-definite: use 1e-6
  sed -i '/cov += torch\.eye/s/1e-8/1e-6/' src/diffusers/modular_pipelines/helios/denoise.py src/diffusers/pipelines/helios/pipeline_helios_pyramid.py
  # python-numpy 2.6 np.linspace rejects torch tensors as start and stop: pass them as floats
  sed -i 's/np\.linspace(timestep_max, timestep_min,/np.linspace(float(timestep_max), float(timestep_min),/' src/diffusers/schedulers/scheduling_helios.py src/diffusers/schedulers/scheduling_helios_dmd.py
  # python-opencv has no pip metadata, so it is reported as missing: look for its cv2 module instead
  sed -i 's/_opencv_available = _opencv_version is not None/_opencv_available = importlib.util.find_spec("cv2") is not None/' src/diffusers/utils/import_utils.py
  # the source folder is named diffusers-$pkgver, not diffusers
  sed -i 's|"diffusers/tests/others/test_utils.py"|"tests/others/test_utils.py"|' tests/others/test_utils.py
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    -n 4
    --dist=loadfile
    --deselect tests/schedulers/test_schedulers.py::SchedulerBaseTests::test_default_
  )
  cd "$_name-$pkgver"
  export CUDA_VISIBLE_DEVICES=""
  export HF_HUB_OFFLINE=1
  export OMP_NUM_THREADS=1
  PYTHONPATH="$PWD"/src python -P -m pytest "${pytest_options[@]}" tests/hooks tests/others/test_{dependencies,hub_utils,image_processor,outputs,utils,video_processor}.py tests/schedulers
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}

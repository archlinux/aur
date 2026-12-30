# Maintainer: Smoolak <smoolak@gmail.com>
# Contributor: Daniel Bershatsky <bepshatsky@yandex.ru>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=peft
pkgname=python-$_name
pkgver=0.22.0
pkgrel=3
pkgdesc='State-of-the-art Parameter-Efficient Fine-Tuning.'
arch=('any')
url="https://github.com/huggingface/$_name"
license=('Apache-2.0')
groups=('huggingface')
depends=('python'
         'python-numpy'
         'python-packaging'
         'python-psutil'
         'python-yaml'
         'python-pytorch'
         'python-transformers'
         'python-tqdm'
         'python-accelerate'
         'python-safetensors'
         'python-huggingface-hub')
makedepends=('python-setuptools'
             'python-build'
             'python-installer')
checkdepends=('python-pytest'
              'python-datasets'
              'python-scikit-learn')
optdepends=('python-aqlm: AQLM quantized adapters'

            'python-bitsandbytes: bitsandbytes quantized adapters and optimizers'

            'python-deepspeed: DeepSpeed checkpointing and training'

            'python-diffusers: diffusion-model adapters'

            'python-neural-compressor: Intel neural-compressor quantized adapters'

            'python-scikit-learn: AdaMSS initialization'

            'python-scipy: EVA initialization'

            'python-torchao: torchao quantized adapters'

            'python-transformer-engine: Transformer Engine layers')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "frod-checkpoint-basis.patch")
sha256sums=('360193e23c6dd49a491c22bc57bfbdcdea552747d639a3bab67fff2db7101524'
            '79e192b801fd47dcf43765109f9e43760bca31c956e1351697c7ae3375cb5f6c')

prepare() {
  cd "$_name-$pkgver"
  # FRoD only saves one half of its matrix decomposition, and the other half computed at loading doesn't fit it when LAPACK returns other signs: compute it from the saved half
  patch -Np1 -i ../frod-checkpoint-basis.patch
}

build() {
  cd "$_name-$pkgver"
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    --override-ini="addopts="
    -k 'not test_from_pretrained[ and not cache_dir and not runtime_config'
  )
  cd "$_name-$pkgver"
  export CUDA_VISIBLE_DEVICES=""
  export HF_HUB_OFFLINE=1
  export OMP_NUM_THREADS=1
  PYTHONPATH="$PWD"/src python -P -m pytest "${pytest_options[@]}" tests/test_{adamss_asa,bdlora,bufferdict,config,deft,frod,loha,lora_ga,lorafa,loraplus,mapping,osf,paca,pvera,randlora,riemannian_lora,shira,unilora,vblora,velora,vera}.py
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}

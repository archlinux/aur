# Maintainer: Arzet Ro <arzeth0@gmail.com>
pkgname=python-deepspeed
pkgver=0.20.4
pkgrel=1
pkgdesc="DeepSpeed is a deep learning optimization library that makes distributed training and inference easy, efficient, and effective."
#depends=(python python-hjson ninja python-numpy python-packaging python-psutil python-py-cpuinfo python-pydantic python-pynvml python-pytorch python-tqdm)
#depends+=(python-cupy python-huggingface-hub tensorboard python-transformers python-mpi4py python-tabulate python-fairscale python-safetensors)
depends=(
	# according to `requirements.txt` (in `requirements/`):
	python-einops
	python-hjson
	python-pytorch
	python-torchvision
	python-py-cpuinfo
	libaio
	ca-certificates
	python-certifi
	python-pydantic
	python-psutil
	python-numpy
	python-msgpack
	python-tqdm

	# requirements-autotuning-ml.txt
	python-tabulate python-xgboost
	# ..... or `python-xgboost-cuda`.
	# Also `python-hjson` but it's already listed in `requirements.txt`.

	# requirements-deepcompile.txt
	python-scipy

	# requirements-inf.txt
	python-protobuf python-safetensors python-sentencepiece 'python-transformers>=4.45.0'
	# also: `lm-eval==0.3.0` and `qtorch` and `google`

	# requirements-sd.txt
	python-diffusers

	# requirements-sd.txt, requirements-triton.txt
	python-triton

	# ... Dependencies can also be found in `/environment.yml`,
	# which, unlike `/requirements/*.txt`, mention `python-torchaudio`.
	# My compilation failed when my python-torchaudio wasn't working:
	# `OSError: /usr/lib/python3.14/site-packages/torchaudio/lib/libtorchaudio.so: undefined symbol: _ZN3c104cuda29c10_cuda_check_implementationEiPKcS2_ib`
	python-torchaudio
)
# from accelerator import get_accelerator
makedepends=(python-build python-installer python-wheel ninja)
optdepends=(
	# requirements-torchembed.txt
		'python-torchembed>=0.3.0: Optional fused RoPE backend'
)
arch=('x86_64') # same as python-pytorch, python-torchvision
url="https://github.com/deepspeedai/DeepSpeed"
license=('Apache-2.0')
# Downloaded .tar.gz is 193 MiB, but building takes ~5 sec;
# and .pkg.tar.zst is 4 MiB if `-18` is passed to `zstd`
# in your `/etc/makepkg.conf`'s `COMPRESSZST=`.
source=("$url/archive/refs/tags/v$pkgver.tar.gz")
sha384sums=('92bfcd44edb8f66b26f6a9dbc4cd03681367a4342602da732b845706e0bfc1c802e8867ede8a4fea62754cb7037cf3bf')

prepare() {
	cd "${srcdir}/DeepSpeed-$pkgver"

	# Fix WARNING Package 'deepspeed.ops.csrc.xpu.adagrad' is absent from the `packages` configuration.
	# and 44 similar messages each followed by a big wall of text.
	sed -i \
		-e 's/from setuptools import setup, find_packages/from setuptools import setup, find_namespace_packages/' \
		-e "s/packages=find_packages(include=\['deepspeed', 'deepspeed.\*'\])/packages=find_namespace_packages(include=['deepspeed', 'deepspeed.*'])/" \
		setup.py
}

build() {
	cd "${srcdir}/DeepSpeed-$pkgver"
	python -m build --wheel --no-isolation
}

package() {
	cd "${srcdir}/DeepSpeed-$pkgver"
	python -m installer --destdir="$pkgdir" dist/*.whl

	# `ds` and `dsr` are too short; we'd better
	# avoid possible collisions with other packages.
	# The package already provides /usr/bin/{deepspeed,ds_report}
	# which are exactly the same, i.e. aliases.
	rm "$pkgdir/usr/bin/ds"{,r}
}

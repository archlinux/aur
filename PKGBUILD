# Maintainer: Smoolak <smoolak@gmail.com>
# Contributor: Daniel Bershatsky <bepshatsky@yandex.ru>
# Contributor: @xiota
# Contributor: Alexander F. Rødseth <xyproto@archlinux.org>
# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name=diffusers
pkgname=python-$_name
pkgver=0.43.0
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
checkdepends=('python-ftfy'
              'python-datasets'
              'python-jinja'
              'python-opencv'
              'python-librosa'
              'python-parameterized'
              'python-protobuf'
              'python-pytest'
              'python-pytest-timeout'
              'python-pytest-xdist'
              'python-requests-mock'
              'python-sentencepiece'
              'python-scipy'
              'python-tiktoken'
              'python-torchsde'
              'python-torchvision'
              'python-torchaudio'
              'python-transformers'
              'python-accelerate'
              'tensorboard'
              'python-pytorch'
              'ruff')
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

            'python-flashpack: flashpack')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "flex-attention-cpu.patch"
        "cache-hub-metadata.patch")
sha256sums=('2495f24d19c2d06944eb238738deb1bd57d7be53caf3679d001ea053b13f43af'
            'cee55f0eb0b1440433547cbadeea0480c3997d16434c9ccae6e62828e96bc030'
            '910cc1a47b424a041ff56a783f395c79ec8c3cb4916ecd5350573c1453c87257')

prepare() {
  cd "$_name-$pkgver"
  # python-pytorch 2.16 rejects flex_attention inputs that require gradients on CPU, where it also needs over 13 GiB in the tests: use scaled_dot_product_attention there
  patch -Np1 -i ../flex-attention-cpu.patch
  # python-pytorch 2.16 removed torch.jit.script: drop the decorator, the function works without it
  sed -i '/^@torch\.jit\.script$/d' src/diffusers/pipelines/kolors/text_encoder.py
  # the tests repeat the same Hugging Face lookups and mostly wait for its limit of 500 anonymous API calls per 5 minutes: remember them
  patch -Np1 -i ../cache-hub-metadata.patch
  # 1e-8 is below float32 precision, so OpenBLAS finds the covariance matrix not positive-definite: use 1e-6
  sed -i '/cov += torch\.eye/s/1e-8/1e-6/' src/diffusers/modular_pipelines/helios/denoise.py src/diffusers/pipelines/helios/pipeline_helios_pyramid.py
  # test_encode_prompt_works_in_isolation drops the 16 token limit and pads to 32768 tokens, which needs 11 GiB: keep the limit
  sed -i '/^    pipeline_class = PRXPixelPipeline$/a\    text_stack_component_names = ("text", "tokenizer", "prompt")' tests/pipelines/prx/test_pipeline_prx_pixel.py
  # guidance has no effect in this test (empty prompts, layer initialized to zero), so rounding decides its result: use a prompt and non-zero weights
  sed -i '/def test_inference_with_cfg/,/def test_inference_with_prompt_embeds/{s/^        pipe = self.get_pipeline()$/&\n        torch.nn.init.normal_(pipe.transformer.blocks[0].modulation.lin.weight, std=0.02)/;s/self.run_pipe(pipe, guidance/self.run_pipe(pipe, prompt="a prompt", guidance/}' tests/pipelines/prx/test_pipeline_prx_pixel.py
  # python-transformers 5.27 renamed the past_key_values argument to cache: pass it by position, as upstream does now
  sed -i '/create_diffusion_decoder_attention_mask(/,/)$/{s/config=self.model.config/self.model.config/;s/inputs_embeds=torch.empty/torch.empty/;s/past_key_values=past_key_values/past_key_values/}' src/diffusers/pipelines/diffusion_gemma/pipeline_diffusion_gemma.py
  # python-opencv has no pip metadata, so it is reported as missing: look for its cv2 module instead
  sed -i 's/_opencv_available = _opencv_version is not None/_opencv_available = importlib.util.find_spec("cv2") is not None/' src/diffusers/utils/import_utils.py
  # python-pytorch 2.16 has torch.mps.Stream in every build, which raises RuntimeError without MPS support
  sed -i '/pytest.raises(AttributeError, match="Stream")/s/AttributeError/(AttributeError, RuntimeError)/' tests/others/test_utils.py
  # the source folder is named diffusers-$pkgver, not diffusers
  sed -i 's|"diffusers/tests/others/test_utils.py"|"tests/others/test_utils.py"|' tests/others/test_utils.py
  # arrays can't be compared with == once they are copied: compare their values, as upstream does now
  sed -i 's/assert x == unflattened_x$/np.testing.assert_equal(x.images, unflattened_x.images)/' tests/others/test_outputs.py
  # float16 rounding differs by up to 5e-3 between CPUs: use the tolerance of upstream's other autoencoder tests
  sed -i 's/torch.float16: (2e-3, 1e-3)/torch.float16: (1e-2, 1e-3)/' tests/models/autoencoders/test_models_autoencoder_kl.py
  # Python 3.14 rejects a bare % in argparse help strings
  sed -i 's/which 25% of/which 25%% of/' examples/text_to_image/train_text_to_image_sdxl.py
  # Python 3.14 starts data loader workers with forkserver, which can't pickle the local functions of this script: use fork
  sed -i 's/^if __name__ == "__main__":$/&\n    torch.multiprocessing.set_start_method("fork", force=True)/' examples/t2i_adapter/train_t2i_adapter_sdxl.py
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
    --max-worker-restart=0
    --dist=loadfile
    --override-ini=tmp_path_retention_policy=failed
    --ignore-glob='examples/*lora*'
  )
  cd "$_name-$pkgver"
  export HF_HUB_DOWNLOAD_TIMEOUT=60
  export OMP_NUM_THREADS=1
  export PYTEST_TIMEOUT=600
  PYTHONPATH="$PWD"/src python -P -m pytest "${pytest_options[@]}" tests examples
}

package() {
  cd "$_name-$pkgver"
  python -m installer --destdir="$pkgdir" dist/*.whl
}

# Maintainer: Selene Bray-Hernandez <selebray1998@gmail.com>

pkgbase=gimp-openvino
pkgname=gimp-openvino
pkgver=3.3.0
pkgrel=1
pkgdesc="Intel OpenVINO AI Plugins for GIMP"
arch=('x86_64')
url="https://github.com/intel/openvino-ai-plugins-gimp"
license=('Apache-2.0' 'MIT')
depends=(
  'gimp'
  'python-gobject'
  'python-pytorch'
  'python-torchvision'
  'python-numpy'
  'python-scipy'
  'python-scikit-image'
  'python-scikit-learn'
  'python-opencv'
  'python-requests'
  'python-protobuf'
  'python-psutil'
  'python-matplotlib'
  'python-sentencepiece'
  'python-pydantic'
  'python-hf-xet'
  'python-safetensors'
  'python-regex'
  'python-pillow'
  'python-yaml'
  'python-packaging'
  'python-tqdm'
  'python-filelock'
  'python-beautifulsoup4'
  'python-httpx'
  'python-importlib-metadata'
  'python-setuptools'
  'python-openvino-telemetry'
  'python-pydot'
  'python-rich'
  'python-click'
  'python-fsspec'
  'python-urllib3'
  'python-soupsieve'
  'python-shellingham'
  'python-typing_extensions'
)
optdepends=(
  'intel-compute-runtime: Intel GPU acceleration for OpenVINO'
  'intel-npu-driver: NPU acceleration support'
  'openvino-intel-gpu-plugin: Intel GPU plugin for OpenVINO'
)
makedepends=('git' 'uv')
source=("openvino-ai-plugins-gimp-$pkgver.tar.gz::https://github.com/intel/openvino-ai-plugins-gimp/archive/refs/tags/$pkgver.tar.gz"
        "optimum-intel::git+https://github.com/huggingface/optimum-intel.git#commit=20390257acb98993f99cdd3bf4df1c983eccadef")
sha256sums=('78b14eda6562cccdd149403bfa9cdea9cb6cc67bc7047afb3cb80fef0c9b2c98'
            'SKIP')

build() {
  umask 022
  cd "$srcdir/openvino-ai-plugins-gimp-$pkgver"

  # Private venv with system site-packages so GIMP's gi bindings remain visible
  # while conflicting upstream pins are isolated from the system Python.
  uv venv --clear --system-site-packages --python /usr/bin/python3 "$srcdir/venv"

  UV_LINK_MODE=copy uv pip install --python "$srcdir/venv/bin/python" --no-deps \
    'gdown==7.0.1' \
    'peft==0.22.0' \
    'controlnet-aux==0.0.10' \
    'tomesd==0.1.3' \
    'transformers==5.10.4' \
    'diffusers==0.37.1' \
    'timm==0.4.5' \
    'optimum==2.3.1' \
    'accelerate==1.16.0' \
    'nncf==3.5.0' \
    'einops==0.8.2' \
    'huggingface-hub==1.21.0' \
    'tokenizers==0.22.2' \
    'networkx==3.6.1' \
    'ninja==1.13.2' \
    'typer==0.25.1' \
    'openvino==2026.5.1' \
    'openvino-tokenizers==2026.5.1.0' \
    'openvino-genai==2026.5.1.0' \
    "$srcdir/optimum-intel"
  UV_LINK_MODE=copy uv pip install --python "$srcdir/venv/bin/python" --no-deps .
}

package() {
  umask 022
  cd "$srcdir/openvino-ai-plugins-gimp-$pkgver"

  local pyver
  pyver=$(python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")

  install -d "$pkgdir/opt/gimp-openvino"
  cp -a "$srcdir/venv" "$pkgdir/opt/gimp-openvino/venv"

  # Make console-script shebangs point at the installed venv path.
  find "$pkgdir/opt/gimp-openvino/venv/bin" -maxdepth 1 -type f \
    -exec sed -i "s|$srcdir/venv|/opt/gimp-openvino/venv|g" {} +

  local site_packages="$pkgdir/opt/gimp-openvino/venv/lib/python$pyver/site-packages"

  # Normalize permissions (uv cache may preserve a restrictive umask).
  chmod -R u+rwX,go+rX "$pkgdir/opt/gimp-openvino/venv"
  find "$pkgdir/opt/gimp-openvino/venv/bin" -maxdepth 1 -type f ! -name 'activate*' -exec chmod 755 {} +

  # Remove direct_url metadata pointing at temporary makepkg source dirs.
  find "$site_packages" -name direct_url.json -delete

  # Default model/config locations to XDG user dirs (matches wrapper below).
  sed -i \
    -e 's|os.path.expanduser("~"), "openvino-ai-plugins-gimp"|os.path.expanduser("~"), ".local/share/gimp-openvino/models"|' \
    -e 's|os.path.join(os.path.dirname(__file__))|os.path.join(os.path.expanduser("~"), ".local/share/gimp-openvino/config")|' \
    "$site_packages/gimpopenvino/plugins/openvino_utils/tools/tools_utils.py"

  local plugindir="$pkgdir/usr/lib/gimp/3.0/plug-ins"
  for d in openvino_utils semseg_ov stable_diffusion_ov superresolution_ov fastsd_ov; do
    mkdir -p "$plugindir/$d"
    if [[ -d "$site_packages/gimpopenvino/plugins/$d" ]]; then
      cp -r "$site_packages/gimpopenvino/plugins/$d"/* "$plugindir/$d/"
    fi
  done
  # Point plugin entry scripts at the bundled venv and mark only real plugins executable.
  chmod -R u+rwX,go+rX "$plugindir"
  local entry
  for entry in "$plugindir"/semseg_ov/semseg_ov.py \
    "$plugindir"/stable_diffusion_ov/stable_diffusion_ov.py \
    "$plugindir"/superresolution_ov/superresolution_ov.py \
    "$plugindir"/fastsd_ov/fastsd_ov.py; do
    if [[ -f "$entry" ]]; then
      sed -i '1s|^#!/usr/bin/env python3|#!/opt/gimp-openvino/venv/bin/python3|' "$entry"
      chmod 755 "$entry"
    fi
  done

  mkdir -p "$pkgdir/usr/bin"
  cat > "$pkgdir/usr/bin/openvino-ai-gimp" <<'WRAPPER'
#!/bin/bash
export GI_TYPELIB_PATH=/usr/lib/x86_64-linux-gnu/girepository-1.0:/usr/local/lib/x86_64-linux-gnu/girepository-1.0
export LD_LIBRARY_PATH=/usr/local/lib/x86_64-linux-gnu

GIMP_OPENVINO_VENV=/opt/gimp-openvino/venv
# Plugin scripts use "#!/usr/bin/env python3"; prefer the bundled venv interpreter.
export PATH="$GIMP_OPENVINO_VENV/bin:$PATH"

# User models/config directory — plugins download/cache models here instead of system root
USER_MODELS_DIR="$HOME/.local/share/gimp-openvino/models"
USER_CONFIG_DIR="$HOME/.local/share/gimp-openvino/config"

mkdir -p "$USER_MODELS_DIR" "$USER_CONFIG_DIR"
export GIMP_OPENVINO_MODELS_PATH="$USER_MODELS_DIR"
export GIMP_OPENVINO_CONFIG_PATH="$USER_CONFIG_DIR"

# Generate config with weight_path pointing to the user models directory
"$GIMP_OPENVINO_VENV/bin/python" -c "from gimpopenvino import install_utils; install_utils.complete_install(repo_weights_dir=None)"

exec gimp-3 "$@"
WRAPPER
  chmod 755 "$pkgdir/usr/bin/openvino-ai-gimp"

  if [[ -f "LICENSE" ]]; then
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  elif [[ -f "LICENSE.md" ]]; then
    install -Dm644 LICENSE.md "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  fi

  if [[ -d "Docs" ]]; then
    mkdir -p "$pkgdir/usr/share/doc/$pkgname"
    cp -r Docs/* "$pkgdir/usr/share/doc/$pkgname/"
  fi
}

# Maintainer: cantosun99 <privat at cantosun dot de>
pkgname=vllm-xpu
pkgver=0.35.0
pkgrel=1
pkgdesc="vLLM optimized for Intel Arc GPUs"
arch=('x86_64')
url="https://github.com/vllm-project/vllm"
license=('MIT')
# vLLM 0.34.0 supports Python >=3.11,<3.15, and the XPU stack (torch 2.15.0+xpu,
# triton 3.9.0+xpu, vllm_xpu_kernels) ships wheels for Python 3.14, so we use
# the system Python.
depends=('python' 'intel-compute-runtime' 'level-zero-loader' 'intel-gmmlib' 'intel-deep-learning-essentials')
makedepends=('python' 'cmake' 'ninja' 'gcc' 'curl')
provides=('vllm')
conflicts=('vllm')
source=("vllm-${pkgver}.tar.gz::https://github.com/vllm-project/vllm/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('26a02ee58bf51eef107d7e96a1579b2fb5a38479b28555a45bfbf204e7367b0f')
install=$pkgname.install

build() {
  cd "vllm-${pkgver}"

  # Source Intel OneAPI environment for the SYCL compiler
  if [ -f /opt/intel/oneapi/setvars.sh ]; then
    source /opt/intel/oneapi/setvars.sh > /dev/null 2>&1 || true
  else
    echo "ERROR: /opt/intel/oneapi/setvars.sh not found."
    echo "Please ensure intel-deep-learning-essentials is fully installed."
    exit 1
  fi

  # Set XPU target and limit RAM usage (MAX_JOBS)
  export VLLM_TARGET_DEVICE=xpu
  export MAX_JOBS=${MAX_JOBS:-$(nproc)}

  # Fix for setuptools-scm failing on GitHub release tarballs (missing .git folder)
  export SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver
}

package() {
  cd "vllm-${pkgver}"

  # Re-source OneAPI for the package step
  if [ -f /opt/intel/oneapi/setvars.sh ]; then
    source /opt/intel/oneapi/setvars.sh > /dev/null 2>&1 || true
  fi

  export VLLM_TARGET_DEVICE=xpu
  export MAX_JOBS=${MAX_JOBS:-$(nproc)}
  export SETUPTOOLS_SCM_PRETEND_VERSION=$pkgver

  # Create an isolated virtual environment directly in the install prefix.
  # We use --without-pip to avoid relying on the interpreter's bundled ensurepip.
  # This perfectly bypasses PEP 668 (EXTERNALLY-MANAGED) restrictions!
  /usr/bin/python3 -m venv --without-pip "$pkgdir/opt/vllm-xpu"

  # Download and install pip directly into the isolated venv
  curl -sS https://bootstrap.pypa.io/get-pip.py | "$pkgdir/opt/vllm-xpu/bin/python"

  local _pip="$pkgdir/opt/vllm-xpu/bin/python -m pip"

  # Upgrade pip and wheel
  $_pip install --upgrade pip wheel setuptools

  # Find the correct XPU requirements file (vLLM changed its folder structure recently)
  local _req_file=""
  if [ -f requirements-xpu.txt ]; then
    _req_file="requirements-xpu.txt"
  elif [ -f requirements/xpu.txt ]; then
    _req_file="requirements/xpu.txt"
  fi

  # Install XPU specific requirements.
  # We force the extra index URL to guarantee pip finds triton==3.9.0+xpu!
  if [ -n "$_req_file" ]; then
    $_pip install -v --extra-index-url https://wheels.vllm.ai/xpu/ -r "$_req_file"
  fi

  # Build and install vLLM
  $_pip install -v --extra-index-url https://wheels.vllm.ai/xpu/ .

  # Fix shebang paths that were hardcoded to the build directory.
  # During package creation, pip writes shebangs pointing to the build tree
  # (e.g., /home/user/.../pkg/vllm-xpu/opt/vllm-xpu/bin/python), which no longer
  # exists after installation. Rewrite them to point to the final install location.
  local _build_python="$pkgdir/opt/vllm-xpu/bin/python"
  local _final_python="/opt/vllm-xpu/bin/python"
  find "$pkgdir/opt/vllm-xpu/bin" -type f -print0 | \
    xargs -0 sed -i "s|#!${_build_python}|#!${_final_python}|g"

  # Create wrapper scripts in /usr/bin
  install -d "$pkgdir/usr/bin"

  # Wrapper for OpenAI API server (legacy entry point alias)
  cat <<'EOF' > "$pkgdir/usr/bin/vllm-xpu"
#!/bin/bash
[ -f /opt/intel/oneapi/setvars.sh ] && source /opt/intel/oneapi/setvars.sh > /dev/null 2>&1 || true
exec /opt/vllm-xpu/bin/vllm serve "$@"
EOF
  chmod +x "$pkgdir/usr/bin/vllm-xpu"

  # Wrapper for vllm CLI (e.g. vllm serve, vllm bench)
  cat <<'EOF' > "$pkgdir/usr/bin/vllm-serve-xpu"
#!/bin/bash
[ -f /opt/intel/oneapi/setvars.sh ] && source /opt/intel/oneapi/setvars.sh > /dev/null 2>&1 || true
exec /opt/vllm-xpu/bin/vllm "$@"
EOF
  chmod +x "$pkgdir/usr/bin/vllm-serve-xpu"
}

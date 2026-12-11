# Maintainer: Smoolak <smoolak@gmail.com>

pkgbase=nixl
pkgname=('nixl' 'python-nixl')
pkgver=1.6.0
pkgrel=1
pkgdesc='NVIDIA Inference Xfer Library: high-throughput, low-latency point-to-point data transfer for distributed inference'
arch=('x86_64')
url='https://github.com/ai-dynamo/nixl'
license=('Apache-2.0')
depends=(
  'openucx'
  'rdma-core'
  'abseil-cpp'
  'libfabric'
  'libaio'
  'liburing'
  'cuda>=13' # CUDA-enabled plugins link libcudart.so.13.
  'nvidia-utils'
  'hwloc'
  'numactl'
  'tomlplusplus'
  'prometheus-cpp'
)
makedepends=(
  'meson'
  'ninja'
  'cmake'
  'git'
  'pkgconf'
  'asio'
  'taskflow'
  'pybind11'
  'python'
  'python-numpy'
  'python-pytorch'
  'gtest'
  'cuda>=13.5'
)
checkdepends=(
  'python-pytest'
  'python-pytest-timeout'
)
source=(
  "$pkgbase-$pkgver.tar.gz::https://github.com/ai-dynamo/nixl/archive/refs/tags/v$pkgver.tar.gz"
  'missing-fstream.patch'
  'system-prometheus-cpp.patch'
  'test-harness-fixes.patch'
  'posix-operation-lifetime.patch'
  'gds-smoke-cli.patch'
  'ucx-device-header-guard.patch'
)
sha256sums=(
  'a90d09d74e5cc753527e52db02d7779eae231353cadee46881f436011c105b61'
  'bbdc411a11f827b90641a18bceabbf4ef5f30abcf831b10a1c142fbabbcb24f4'
  '4e03a9d4cfd93fc224578bbc853a2c9dee6199341551e0dc7a2d9c414f8f5564'
  'd213ffaffc9f609dda2c3b54330a1bbf9159c307a5d7e32d0ffe0c9a322cf1a2'
  'bf31d44528faeaa13128b3768aa01ca54e39aa8898567620306566a530a4d5d9'
  'b5c2ef74ae22e46f6db9f11aaba5f3d0bd9f51f31e26e3e245c77fb17c833cc3'
  'e55449587473f4f4c3d3a9ceb1217063ade43c55d1e0cc8f07836e97d24b3be2'
)

prepare() {
  cd "$srcdir/nixl-$pkgver"

  # configuration.cpp uses std::ofstream but relied on an indirect include that
  # is absent with the current Arch toolchain.
  patch -Np1 -i "$srcdir/missing-fstream.patch"

  # Use Arch's prometheus-cpp libraries instead of downloading a Meson
  # subproject, retaining the Prometheus telemetry exporter in offline builds.
  patch -Np1 -i "$srcdir/system-prometheus-cpp.patch"

  # Skip only unavailable io_uring syscalls and retain all AIO data checks.
  # Give the full integration suite its required timeout.
  patch -Np1 -i "$srcdir/test-harness-fixes.patch"
  # Requests outlive the caller's operation argument; retain its value.
  patch -Np1 -i "$srcdir/posix-operation-lifetime.patch"
  # Preserve a distinct skip status when the GDS backend is unavailable.
  # An unavailable backend is a skip, distinct from a successful data transfer.
  patch -Np1 --fuzz=0 -i "$srcdir/gds-smoke-cli.patch"
  patch -Np1 --fuzz=0 -i "$srcdir/ucx-device-header-guard.patch"
}

build() {
  cd "$srcdir/nixl-$pkgver"

  # CUDA 13.5 supports Arch’s GCC 16 for the GPU and GPUDirect Storage code.
  export CUDA_HOME=/opt/cuda
  export PATH="/opt/cuda/bin:${PATH}"
  export CUDAHOSTCXX=/usr/bin/g++ NVCC_CCBIN=/usr/bin/g++

  # Meson forwards Arch's host LDFLAGS to nvcc for the mixed C++/CUDA
  # test binary. Translate the option syntax so nvcc still device-links
  # the relocatable CUDA object and preserves the host hardening flags.
  cat > "$srcdir/nvcc-meson" <<'EOF'
#!/bin/bash
set -euo pipefail
args=()
for arg in "$@"; do
  case "$arg" in
    -Wl,*) args+=("-Xlinker=${arg#-Wl,}") ;;
    -flto*) args+=("-Xcompiler=$arg") ;;
    *) args+=("$arg") ;;
  esac
done
exec /opt/cuda/bin/nvcc "${args[@]}"
EOF
  chmod 755 "$srcdir/nvcc-meson"
  cat > "$srcdir/nvcc.ini" <<'EOF'
[binaries]
cuda = '@DIRNAME@/nvcc-meson'
EOF


  # NIXL's Meson default prefix is /opt/nvidia/nvda_nixl; force /usr (Arch policy).
  # Meson only enters test/ for non-release build types. "plain" preserves the
  # Arch optimization flags, while b_ndebug/log_level retain release semantics
  # and allow the complete upstream test targets to be built from this one tree.
  # Disable backends whose SDKs aren't packaged on Arch (DOCA/GPUNETIO, Mooncake,
  # Azure Blob, HF3FS, UCCL, GUSLI, S3/OBJ and Infinia); keep UCX, POSIX,
  # LIBFABRIC, CUDA GPUDirect Storage and the NVTX tracing backend. The pybind11
  # bindings (nixl_cu13) are built unconditionally and split into python-nixl.
  # --wrap-mode=nodownload: never download a meson subproject wrap; resolve all
  # deps from system packages. Every enabled dependency is packaged (abseil-cpp/
  # asio/liburing/tomlplusplus/taskflow/prometheus-cpp). The system
  # prometheus-cpp keeps the telemetry exporter enabled; only DOCA telemetry
  # no-ops because that SDK is unavailable. Keeps the build offline/reproducible.
  # -Dwerror=false: nixl's default_options sets werror=true, but current Arch
  # abseil marks absl::Mutex::Lock/Unlock/ReaderLock/ReaderUnlock
  # deprecated, which nixl's src/core/sync.h still uses -> -Werror=deprecated-
  # declarations turns it fatal. The methods still work; un-fatal the warnings
  # (distro builds routinely relax upstream -Werror against newer toolchains/libs).
  meson setup build --native-file "$srcdir/nvcc.ini" \
    --prefix=/usr \
    --buildtype=plain \
    --wrap-mode=nodownload \
    -Db_ndebug=true \
    -Dwerror=false \
    -Dlog_level=info \
    -Dbuild_tests=true \
    -Dbuild_examples=false \
    -Dbuild_docs=false \
    -Drust=false \
    -Ddisable_plugins=GPUNETIO,MOONCAKE,AZURE_BLOB,HF3FS,UCCL,GUSLI,OBJ,INFINIA,TELEMETRY_DOCA \
    -Dgds_path=/opt/cuda \
    -Dcudapath_inc=/opt/cuda/include \
    -Dcudapath_lib=/opt/cuda/lib64 \
    -Dinstall_headers=true
  meson compile -C build
}

check() {
  cd "$srcdir/nixl-$pkgver"

  # The POSIX stress test opens 1024 files concurrently.  Only adjust the
  # soft limit: an unprivileged container cannot raise its inherited hard
  # limit, and `ulimit -n` attempts to change both.
  local _hard_nofile _soft_nofile=65536
  _hard_nofile="$(ulimit -Hn)"
  if [[ $_hard_nofile != unlimited ]] && (( _hard_nofile < _soft_nofile )); then
    _soft_nofile=$_hard_nofile
  fi
  ulimit -Sn "$_soft_nofile"
  (( $(ulimit -Sn) >= 2048 ))

  # A non-debug Meson build does not generate upstream's build-tree plugin
  # manifest. Give generic CPU tests a directory containing the CPU-capable
  # backends plus the mock. The main gtest binary adds its own mocks directory,
  # which receives every compiled backend. Populate every directory that gtest
  # registers so cross-plugin lookups do not produce false missing-file errors.
  local _cpu_plugins="$PWD/build/test-plugins-cpu"
  local _gtest_plugins="$PWD/build/test/gtest/mocks"
  local _prometheus_plugins="$PWD/build/src/plugins/telemetry/prometheus_mp"
  local _nvtx_plugins="$PWD/build/src/plugins/tracing/nvtx"
  local _plugin
  mkdir -p "$_cpu_plugins"

  for _plugin in \
    build/test/gtest/mocks/libplugin_MOCK_BACKEND.so \
    build/src/plugins/ucx/libplugin_UCX.so \
    build/src/plugins/posix/libplugin_POSIX.so \
    build/src/plugins/libfabric/libplugin_LIBFABRIC.so
  do
    test -e "$_plugin"
    ln -sf "$PWD/$_plugin" "$_cpu_plugins/"
  done

  find build/src/plugins build/test/gtest/mocks -type f \
    \( -name 'libplugin_*.so' -o -name 'libtelemetry_exporter_*.so' \) \
    -print0 |
    while IFS= read -r -d '' _plugin; do
      local _plugin_dir
      for _plugin_dir in \
        "$_gtest_plugins" "$_prometheus_plugins" "$_nvtx_plugins"
      do
        if [[ "$PWD/$_plugin" != "$_plugin_dir/${_plugin##*/}" ]]; then
          ln -sf "$PWD/$_plugin" "$_plugin_dir/"
        fi
      done
    done

  # The deferred-discovery case must start with an unloaded mock backend.
  # Earlier tests in the same process can leave it loaded in the singleton.
  local _deferred_test=LoadedPluginTestFixture.DeferredDiscoveryTest
  export MESON_TEST_MAX_LINES=0
  NIXL_PLUGIN_DIR="$_cpu_plugins" NIXL_CI_NON_GPU=1 \
  GTEST_FILTER="-$_deferred_test" \
    meson test -C build --no-rebuild --print-errorlogs
  NIXL_PLUGIN_DIR="$_cpu_plugins" NIXL_CI_NON_GPU=1 \
  GTEST_FILTER="$_deferred_test" \
    meson test -C build --no-rebuild --print-errorlogs gtest

  # Exercise the Python API against a staged Meson installation, not the source
  # tree. The nixl meta-dispatcher is a separate upstream wheel target, so stage
  # its sources alongside the compiled nixl_cu13 extension just as package() does.
  local _testroot="$srcdir/test-root"
  local _sitedir
  rm -rf "$_testroot"
  DESTDIR="$_testroot" meson install -C build
  _sitedir="$(python -c 'import site; print(site.getsitepackages()[0])')"
  install -dm755 "$_testroot$_sitedir/nixl"
  install -m644 src/bindings/python/nixl-meta/nixl/*.py \
    "$_testroot$_sitedir/nixl/"
  install -m644 src/bindings/python/nixl-meta/nixl_meta_utils.py \
    "$_testroot$_sitedir/"

  PYTHONPATH="$_testroot$_sitedir" \
  LD_LIBRARY_PATH="$_testroot/usr/lib" \
  NIXL_PLUGIN_DIR="$_testroot/usr/lib/plugins" \
    pytest -q test/python

  rm -rf "$_testroot"
}

package_nixl() {
  cd "$srcdir/nixl-$pkgver"
  meson install -C build --destdir "$pkgdir"
  # The python bindings (nixl_cu13) belong to python-nixl.
  rm -rf "$pkgdir"/usr/lib/python*
  # Upstream marks its test executables, mock plugin and helper library as
  # installable. They are exercised in check() but are not runtime interfaces.
  rm -rf "$pkgdir/usr/bin"
  rm -f \
    "$pkgdir/usr/lib/libnixl_test_utils.so" \
    "$pkgdir"/usr/lib/plugins/libplugin_MOCK{,_STALE}_BACKEND.so \
    "$pkgdir"/usr/lib/plugins/libtelemetry_exporter_mock_{bind_failed,stale}.so \
    "$pkgdir"/usr/lib/plugins/libtrace_backend_{mock_stale,recorder}.so
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

package_python-nixl() {
  pkgdesc='Python bindings for NIXL (NVIDIA Inference Xfer Library)'
  depends=('nixl' 'python' 'openucx' 'python-numpy' 'python-pytorch')

  cd "$srcdir/nixl-$pkgver"
  meson install -C build --destdir "$pkgdir"

  # Keep only the python site-packages (the cuda-specific nixl_cuXX bindings);
  # the C++ libraries and headers are shipped by the nixl package.
  find "$pkgdir/usr" -mindepth 1 -maxdepth 1 ! -name lib -exec rm -rf {} +
  find "$pkgdir/usr/lib" -mindepth 1 -maxdepth 1 ! -name 'python*' -exec rm -rf {} +

  # NIXL ships the bindings as nixl_cuNN; dynamo (and users) `import nixl`. Install
  # upstream's meta wrapper (nixl-meta) that redirects `nixl` -> the installed
  # nixl_cuNN, so `import nixl` works.
  local sitedir
  sitedir="$(python -c 'import site; print(site.getsitepackages()[0])')"
  install -dm755 "$pkgdir$sitedir/nixl"
  install -m644 src/bindings/python/nixl-meta/nixl/*.py \
    "$pkgdir$sitedir/nixl/"
  install -m644 src/bindings/python/nixl-meta/nixl_meta_utils.py \
    "$pkgdir$sitedir/"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

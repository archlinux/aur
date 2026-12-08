# Maintainer: Smoolak <smoolak@gmail.com>
pkgname=python-transfer-queue
pkgver=0.2.0
pkgrel=1
pkgdesc='Asynchronous streaming tensor data management for distributed training'
arch=('x86_64')
# Keep GCC LTO objects out of the Rust link and preserve wheel RECORD bytes.
options=('!lto' '!strip')
url='https://github.com/Ascend/TransferQueue'
license=('Apache-2.0')
depends=(
    'gcc-libs' 'glibc' 'python' 'python-cloudpickle' 'python-hydra-core' 'python-msgspec'
    'python-numpy' 'python-omegaconf' 'python-prometheus_client>=0.20.0'
    # Public Hydra imports Packaging at runtime from hydra.version.
    'python-packaging'
    'python-psutil' 'python-pytorch' 'python-pyzmq' 'python-ray'
    'python-tensordict>=0.10.0'
    # The upstream ray[default] requirement, using packaged providers.
    'python-aiohttp' 'python-aiohttp-cors' 'python-colorful' 'python-grpcio'
    'python-opencensus' 'python-opentelemetry-sdk'
    'python-opentelemetry-exporter-prometheus' 'python-smart-open'
    'python-virtualenv' 'py-spy'
    # The public py-spy binary links libunwind but declares it only for building.
    'libunwind'
)
# Public Hydra imports pkg_resources while building. Pyvers uses pip.
makedepends=('python-pkg-resources' 'python-pip' 'python-build' 'python-installer' 'python-setuptools>=62.4' 'python-setuptools-rust>=1.10' 'python-wheel' 'cargo')
checkdepends=('python-pytest>=7' 'python-pytest-asyncio>=0.20' 'python-pytest-mock')
optdepends=('python-netifaces: network interface discovery for Yuanrong storage')
source=("$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        'msgpack-container-cycle.patch')
sha256sums=('49aeadd82b80152e0b35909f22aa82716c729d06fd6c9336d269876e2ddb0206'
            '56b92aa73b4bf66182e206695a20348a9cb0988996b49d83e02d8184991c6bdd')

prepare() {
    cd "TransferQueue-$pkgver"
    patch -Np1 --fuzz=0 -i "$srcdir/msgpack-container-cycle.patch"
    # Package only the public namespace and require the Linux Rust extension.
    sed -i '/^\[tool.setuptools.packages.find\]$/a include = ["transfer_queue*"]' pyproject.toml
    sed -i 's/^optional = true$/optional = false/' pyproject.toml
    CARGO_HOME="$srcdir/cargo-home" cargo fetch --locked
    # The upstream fixture mocks an optional module that need not exist.
    # create=True makes its attribute patch consistent with that premise.
    sed -i 's/"transfer_queue.storage.clients.yuanrong_client.datasystem", ds_mock)/"transfer_queue.storage.clients.yuanrong_client.datasystem", ds_mock, create=True)/' \
        tests/test_yuanrong_storage_client_e2e.py
}

build() {
    cd "TransferQueue-$pkgver"
    CARGO_HOME="$srcdir/cargo-home" CARGO_NET_OFFLINE=true \
        python -m build --wheel --no-isolation
}

check() {
    cd "TransferQueue-$pkgver"
    CARGO_HOME="$srcdir/cargo-home" cargo test --offline --locked -p tq-controller
    local site
    site=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    python -m installer --destdir="$srcdir/check-root" dist/*.whl
    cp -a tests "$srcdir/check-tests"
    # Some upstream fixtures resolve the installed configuration relative to tests.
    install -Dm644 "$srcdir/check-root$site/transfer_queue/config.yaml" \
        "$srcdir/transfer_queue/config.yaml"
    cd "$srcdir"
    PYTHONPATH="$srcdir/check-root$site" python -c 'import transfer_queue._controller_engine'
    # Run each module in a fresh process so Ray workers and object stores
    # from one module do not accumulate across the full suite.
    local _module _relative _backend _run _status
    local _failed=0
    local -a _modules _backends
    mapfile -d '' _modules < <(find check-tests -type f \( -name 'test_*.py' -o -name '*_test.py' \) -print0 | sort -z)
    for _module in "${_modules[@]}"; do
        _relative=${_module#check-tests/}
        _backends=(python)
        if [[ $_relative == e2e/* ]]; then
            # Upstream runs the E2E suite once per controller.
            _backends+=(rust)
        fi
        for _backend in "${_backends[@]}"; do
            _run="${_backend}-${_relative//\//-}"
            CUDA_VISIBLE_DEVICES= HIP_VISIBLE_DEVICES= ROCR_VISIBLE_DEVICES= \
            TQ_CONTROLLER_BACKEND="$_backend" TQ_TEST_BACKEND=SimpleStorage \
            RAY_DEFAULT_OBJECT_STORE_MAX_MEMORY_BYTES=2147483648 \
            RAY_TMPDIR="$srcdir/ray" PYTHONPATH="$srcdir/check-root$site" \
                python -c 'import transfer_queue, pytest; raise SystemExit(pytest.main())' -v -ra --tb=short -o addopts='' \
                    --basetemp="$srcdir/pytest-tmp-$_run" \
                    --junitxml="$srcdir/pytest-results-$_run.xml" "$_module" || {
                _status=$?
                # This optional module skips at collection when YuanRong is unavailable.
                if [[ $_status != 5 || $_relative != test_yuanrong_client_zero_copy.py ]] ||
                    python -c 'import importlib.util; raise SystemExit(importlib.util.find_spec("yr") is None)'; then
                    _failed=1
                fi
            }
        done
    done
    return "$_failed"
}

package() {
    cd "TransferQueue-$pkgver"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

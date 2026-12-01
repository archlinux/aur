# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-ai-dynamo-runtime
pkgver=1.7.0
pkgrel=1
_commit=1a96a04cc606e5f36c5a473f5127cf9b860679c2
_kernel_commit=b83b1d9304ebfc624709ac46db32b1b6f1ff1615
pkgdesc='NVIDIA Dynamo inference framework runtime (Rust/pyo3 core)'
arch=('x86_64')
url='https://github.com/ai-dynamo/dynamo'
license=('Apache-2.0')
# makepkg's default LTO (-flto=auto) makes the cc crate compile the bundled C libs
# (aws-lc, pcre2, the nixl wrapper) to LTO-bytecode objects, which the non-LTO Rust
# cdylib link can't materialize -> 100s of undefined symbols in _core.abi3.so at
# import. Disable LTO so those archives carry real objects.
options=('!lto' '!strip')
depends=(
  'python'
  'python-pydantic>=2.10.6'
  'python-pydantic<2.15'
  'python-uvloop>=0.21.0'
  'nixl'
  'openucx'
  'ffmpeg'
)
optdepends=(
  # Upstream requires AISimulate only on Python <3.14; it has no Arch/AUR provider.
  'python-aisim=0.14.0b1: AIS mocker performance modeling (currently unavailable in Arch/AUR)'
  'python-nixl: Python NIXL connector support (also supplies NumPy and PyTorch)'
  'python-transformers: logits-processing examples'
)
makedepends=(
  'cargo'
  'clang'
  'cmake'
  'cuda'
  'git'
  'patchelf'
  'protobuf'
  'python-build'
  'python-installer'
  'python-maturin'
  'python-wheel'
  'rust'
)
checkdepends=(
  'etcd'
  'nats-server'
  'python-aiohttp'
  'python-filterpy>=2.0.0'
  'python-grpcio'
  'python-msgspec'
  'python-nixl'
  'python-numpy'
  'python-packaging'
  'python-pandas'
  'python-pmdarima>=2.1.1'
  'python-plotly>=6.0.1'
  'python-prometheus-api-client>=0.6.0'
  'python-prometheus-api-client<1.0.0'
  'python-prometheus_client>=0.23.1'
  'python-prometheus_client<1.0'
  'python-prophet>=1.1.7'
  'python-prophet<2.0.0'
  'python-protobuf'
  'python-psutil'
  'python-kubernetes'
  'python-pytest'
  'python-pytest-asyncio'
  'python-pytest-benchmark'
  'python-pytest-forked'
  'python-pytest-timeout'
  'python-pytest-xdist'
  'python-redis>=6.2.0'
  'python-redis<9.0.0'
  'python-requests'
  'python-scikit-learn>=1.7.2'
  'python-scikit-learn<2.0.0'
  'python-tritonclient'
  'python-transformers'
  'python-yaml>=6.0.3'
)
source=(
  "git+https://github.com/ai-dynamo/dynamo.git#commit=${_commit}"
  "vectorized_copy-${_kernel_commit}.fatbin::https://raw.githubusercontent.com/ai-dynamo/dynamo/${_kernel_commit}/lib/llm/src/block_manager/block/transfer/kernels/vectorized_copy.fatbin"
  'python314-test-cleanup.patch'
  'ffmpeg-91-cargo-lock.patch'
  'ffmpeg-91-cc-lock.patch'
  'lazy-ais-planner.patch'
)
sha256sums=(
  'SKIP'
  'b2119000573efab28d15b7fddd9a48816ad545e199ec821e9092dd0bd69c1508'
  '25350951a0d4d333243087226ba944af2ff4e31dc5d68bb7cc6a1deab3c432ec'
  '3c8d1594fae602cc8a9a8bd28b7352b0d9e4f474a361886a9984a6a92be2d73c'
  '15043b5a1149cface68400b48c5671a855b9e73f91979cc78f03c35140aa064a'
  'f0fe4c02695582ca7b3a4e361741df58b77f34a844dd9ee21dea53d98ffd42d0'
)

pkgver() { echo "$pkgver"; }

prepare() {
  cd dynamo
  # Preserve the single approved binary from its original, explicitly pinned
  # source revision. Reject any change to the copy bundled by this release.
  local kernel=lib/llm/src/block_manager/block/transfer/kernels/vectorized_copy.fatbin
  cmp "$kernel" "$srcdir/vectorized_copy-${_kernel_commit}.fatbin"
  install -m644 "$srcdir/vectorized_copy-${_kernel_commit}.fatbin" "$kernel"
  # 1.4.2 replaced the eager generator adapter with a demand-driven stream.
  # Drop the obsolete Rust/cancellation-test patch and keep resource cleanup.
  patch -Np1 --fuzz=0 -i "$srcdir/python314-test-cleanup.patch"
  # Use the released Rust bindings that support Arch's FFmpeg 9.1 headers.
  patch -Np1 --fuzz=0 -i "$srcdir/ffmpeg-91-cargo-lock.patch"
  patch -Np1 --fuzz=0 -i "$srcdir/ffmpeg-91-cc-lock.patch"

  cd lib/bindings/python
  # maturin's build-requires lists the pip 'patchelf'; Arch provides the binary
  # (makedepends), so drop it so the --no-isolation build-dep check passes.
  sed -i 's/, "patchelf"//' pyproject.toml
  # Trial Arch's Pydantic 2.14 with the retained binding and runtime suites.
  sed -i 's/pydantic>=2\.10\.6,<=2\.13\.5/pydantic>=2.10.6,<2.15/' pyproject.toml
  # Match the feature set used by upstream's production runtime wheel.  Cargo
  # defaults to an intentionally lean library build. Match the common 1.7.0
  # production flags in container/templates/wheel_builder.Dockerfile, including
  # the renamed mm-routing feature and the slot/selection/AIC services.
  python - <<'PY'
from pathlib import Path

path = Path("pyproject.toml")
text = path.read_text(encoding="utf-8")
anchor = "[tool.maturin]\n"
assert text.count(anchor) == 1
path.write_text(
    text.replace(anchor, anchor + 'features = ["kv-indexer", "slot-tracker", "select-service", "mm-routing", "media-ffmpeg", "ais-forward-pass", "request-trace-s3", "nvtx"]\n'),
    encoding="utf-8",
)
PY

  # Fetch the complete locked crate graph for every target, so build() and
  # check() run offline. Maturin's metadata query can need crates for other
  # targets, so do not restrict this fetch to the host target.
  export CARGO_HOME="${srcdir}/cargo"
  cargo fetch --locked
}

build() {
  cd dynamo/lib/bindings/python
  export CARGO_HOME="${srcdir}/cargo" CARGO_NET_OFFLINE=true
  # The CMake builder keeps AWS-LC jitterentropy compiled at -O0.
  export AWS_LC_SYS_CMAKE_BUILDER=1
  # dynamo's code uses tokio's UNSTABLE RuntimeMetrics API (worker_steal_count,
  # worker_mean_poll_time, ...), which require --cfg tokio_unstable. dynamo ships a
  # .cargo/config.toml setting this, but maturin's build doesn't honour those config
  # rustflags, so set it explicitly (env RUSTFLAGS takes precedence over config).
  unset CARGO_ENCODED_RUSTFLAGS
  export RUSTFLAGS="--cfg tokio_unstable${RUSTFLAGS:+ $RUSTFLAGS}"
  # nixl-sys locates NIXL via NIXL_PREFIX (default /opt/nvidia/nvda_nixl); our nixl
  # package is in /usr. With this set, nixl-sys compiles its real wrapper.cpp against
  # libnixl. (Those symbols, and the bundled aws-lc/pcre2, link into the cdylib only
  # because options=('!lto' '!strip') stops the cc crate emitting unlinkable LTO objects.)
  export NIXL_PREFIX=/usr
  # cudarc 0.19.3 only knows CUDA toolkits up to 13.1 and panics on Arch's 13.2.
  # CUDARC_CUDA_VERSION (checked before nvcc detection) pins 13.1 (format
  # majorMINOR0 -> "13010"); CUDA 13.x is forward-compatible so 13.1 bindings work.
  export CUDARC_CUDA_VERSION=13010
  python -m build --wheel --no-isolation
}

check() {
  cd dynamo/lib/bindings/python

  # Non-AIS planner replay must import without the optional AISimulate package.
  python - "$srcdir/dynamo/components/src/dynamo/replay/config.py" <<'PYLAZY'
from pathlib import Path
import sys
path = Path(sys.argv[1])
text = path.read_text()
eager = "from aisimulate.runner import canonical_performance_config\n\n"
call = "    return canonical_performance_config(config, worker_type=worker_type)"
lazy = "    from aisimulate.runner import canonical_performance_config\n\n"
if lazy + call not in text:
    assert text.count(eager) == text.count(call) == 1
    path.write_text(text.replace(eager, "", 1).replace(call, lazy + call, 1))
PYLAZY
  local planner_patch="$startdir/lazy-ais-planner.patch"
  if ! git -C "$srcdir/dynamo" apply --reverse --check "$planner_patch" >/dev/null 2>&1; then
    patch -d "$srcdir/dynamo" -Np1 --fuzz=0 -i "$planner_patch"
  fi
  export CARGO_HOME="${srcdir}/cargo" CARGO_NET_OFFLINE=true
  # The CMake builder keeps AWS-LC jitterentropy compiled at -O0.
  export AWS_LC_SYS_CMAKE_BUILDER=1
  unset CARGO_ENCODED_RUSTFLAGS
  export RUSTFLAGS="--cfg tokio_unstable${RUSTFLAGS:+ $RUSTFLAGS}"
  export NIXL_PREFIX=/usr
  export CUDARC_CUDA_VERSION=13010

  # This crate is an upstream sub-workspace.  Run the same complete Rust test
  # surfaces as upstream CI, including doctests and every target.
  cargo test --locked --features 'kv-indexer,slot-tracker,select-service,mm-routing,media-ffmpeg,ais-forward-pass,request-trace-s3,nvtx' --doc
  # PyO3's extension-module feature correctly leaves Python symbols unresolved
  # in the wheel: the importing interpreter supplies them. The standalone Rust
  # test executable has no such host, and production features retain Python
  # error/drop paths even in otherwise CPU-only Rust tests. Link libpython only
  # into that test executable; do not change features or relink the ABI3 wheel.
  # A narrowly scoped linker adapter also preserves the already compiled Rust
  # dependencies, unlike changing RUSTFLAGS for the whole dependency graph.
  local test_linker="${srcdir}/test-linker"
  python - "$test_linker" <<'PY'
from pathlib import Path
import shutil
import sys
import sysconfig

directory = Path(sys.argv[1])
directory.mkdir(exist_ok=True)
name = "x86_64-linux-gnu-gcc"
real = shutil.which(name)
assert real and not Path(real).is_relative_to(directory)
library = sysconfig.get_config_var("LDLIBRARY")
assert library.startswith("libpython") and ".so" in library
link_flags = ["-L" + sysconfig.get_config_var("LIBDIR"), "-l" + library[3:].split(".so")[0]]
script = directory / name
script.write_text(
    "#!/usr/bin/python\nimport os,sys\nfrom pathlib import Path\n"
    "args=sys.argv[1:]\n"
    "output=args[args.index('-o')+1] if '-o' in args else ''\n"
    "if Path(output).name.startswith('_core-') and '-shared' not in args:\n"
    f"    args += {link_flags!r}\n"
    f"os.execv({real!r}, [{real!r}, *args])\n"
)
script.chmod(0o755)
PY
  # The lifecycle test enters Python::with_gil(). Unlike an imported extension,
  # this standalone executable must also initialize its interpreter. Enable
  # PyO3's embedding initialization only for tests, after building the wheel.
  PATH="$test_linker:$PATH" cargo test --locked --features 'kv-indexer,slot-tracker,select-service,mm-routing,media-ffmpeg,ais-forward-pass,request-trace-s3,nvtx,pyo3/auto-initialize' --all-targets

  local site_packages
  local test_root="${srcdir}/test-install"
  local pytest_tmp="${srcdir}/pytest-tmp"
  site_packages="$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')"
  rm -rf "$test_root" "$pytest_tmp"
  python -m installer --destdir="$test_root" dist/*.whl

  # Prove that the built wheel, rather than only the Rust test artifact, carries
  # the production KV-indexer feature.  The feature-disabled shim prints a
  # diagnostic instead of exposing this CLI help surface.
  PYTHONPATH="$test_root$site_packages" python - \
    >"${srcdir}/.q" 2>&1 <<'PY'
from dynamo.llm import run_kv_indexer

try:
    run_kv_indexer(["--help"])
except SystemExit as exc:
    assert exc.code == 0
else:
    raise AssertionError("the indexer help path did not terminate through clap")
PY
  grep -Fq 'Standalone KV cache indexer' "${srcdir}/.q"
  ! grep -Fq 'not available in this build' "${srcdir}/.q"

  # The upstream Python binding suite is CPU-labelled and provisions
  # local NATS/etcd itself.  Keep it sequential on the canonical ports, as
  # documented by upstream, so no test is removed for lack of a GPU.
  # Upstream runs this binding suite with components/src on PYTHONPATH because
  # three binding tests exercise their integration with dynamo.common. Both
  # trees are PEP 420 namespace-package portions: keep the installed runtime
  # wheel first, and expose only the companion pure-Python namespace portion.
  # grpc 1.82 initializes Abseil while its Cython extension is imported.  That
  # aborts when another native component has already initialized the same
  # process-global logger.  gRPC provides this switch for embedders; disabling
  # its redundant initialization still exercises the complete gRPC path.  The
  # pytest-forked children inherit pytest 9's basetemp cleanup handlers and can
  # remove a shared basetemp from underneath later tmp_path users.  Isolate the
  # upstream files containing forked tests in their own complete invocations;
  # recreate its parent between invocations, then cover every remaining test
  # exactly once in the final invocation. Disable only global output capture:
  # pytest-forked 1.7.5 opens sys.stdout/stderr without retaining ownership;
  # pytest's capture.resume replaces them and raises unclosed-file warnings.
  # -s avoids that collision; all warning filters and test assertions remain.
  # Finish all groups even after a failure, then fail the complete check.
  local test_failure=0
  # patch.dict(sys.modules) restores the entire module registry, unloading
  # unrelated native modules imported inside the fixture. A subsequent Torch
  # import can corrupt CPython state. Restore only the explicitly mocked keys;
  # retain every assertion, including the missing-NIXL import behavior.
  python - <<'PY'
from pathlib import Path

helper = '''
from contextlib import contextmanager

@contextmanager
def _patch_modules(modules, replacements):
    with pytest.MonkeyPatch.context() as patcher:
        for name, value in replacements.items():
            patcher.setitem(modules, name, value)
        yield
'''
for filename in ("test_nixl_connect_lazy_import.py", "test_nixl_connect_unit.py"):
    path = Path("tests") / filename
    text = path.read_text()
    if "def _patch_modules(" not in text:
        assert text.count("patch.dict(\n") == 1
        text = text.replace("patch.dict(\n", "_patch_modules(\n")
        text = text.replace("from unittest.mock import MagicMock, patch", "from unittest.mock import MagicMock")
        path.write_text(text + helper)
PY
  # Tests intentionally leave loop-break requests running (implicit cancellation
  # is not implemented upstream). Tear those requests down explicitly AFTER
  # their assertions, and wait for generators before closing the event loop.
  python - "$srcdir/dynamo/lib/bindings/python/tests/cancellation/test_cancellation.py" <<'PY'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()
if "self._aur_inflight" not in text:
    replacements = [
        (
            '        self.context_metadata: dict[str, str] = {}\n',
            '        self.context_metadata: dict[str, str] = {}\n'
            '        self._aur_inflight = []\n',
        ),
        (
            '        async for response in method(request, context):\n'
            '            yield response\n',
            '        done = asyncio.Event()\n'
            '        self._aur_inflight.append((context, done))\n'
            '        try:\n'
            '            async for response in method(request, context):\n'
            '                yield response\n'
            '        finally:\n'
            '            done.set()\n',
        ),
        (
            '    # Cleanup - cancel server task\n',
            '    # Complete outstanding requests before shutting down the server.\n'
            '    for context, done in handler._aur_inflight:\n'
            '        context.stop_generating()\n'
            '    if handler._aur_inflight:\n'
            '        await asyncio.wait_for(\n'
            '            asyncio.gather(*(done.wait() for _, done in handler._aur_inflight)),\n'
            '            timeout=5,\n'
            '        )\n'
            '    # Cleanup - cancel server task\n',
        ),
    ]
    for old, new in replacements:
        assert text.count(old) == 1, old
        text = text.replace(old, new)
    path.write_text(text)
PY
  # Make pytest-asyncio's fixture loop scopes explicit without suppressing
  # warnings. Ordinary async fixtures are function-scoped. The hello-world
  # subprocess fixture retains its upstream module lifetime on a module loop.
  python - <<'PYSCOPE'
from pathlib import Path

config = Path("../../../pyproject.toml")
text = config.read_text()
setting = 'asyncio_default_fixture_loop_scope = "function"\n'
if setting not in text:
    anchor = 'asyncio_mode = "auto"\n'
    assert text.count(anchor) == 1
    config.write_text(text.replace(anchor, anchor + setting))
path = Path("tests/test_example_hello_world.py")
text = path.read_text()
old = '@pytest.fixture(scope="module")\nasync def server_process(example_dir):'
new = '@pytest_asyncio.fixture(scope="module", loop_scope="module")\nasync def server_process(example_dir):'
if new not in text:
    assert text.count(old) == 1
    text = text.replace(old, new)
    assert text.count('import pytest\n') == 1
    text = text.replace('import pytest\n', 'import pytest\nimport pytest_asyncio\n')
    path.write_text(text)
PYSCOPE
  # pytest 9.2 reports use an internal structured NodeId. The public forked
  # plugin still marshals __dict__ directly. Adapt only this consumer's wire
  # ID exactly as pytest does, preserving all outcomes and process isolation.
  python - <<'PYFORKREPORT'
from pathlib import Path

path = Path("tests/conftest.py")
text = path.read_text()
hook = 'def pytest_configure(config):\n    import pytest_forked\n\n    original = pytest_forked.serialize_report\n\n    def serialize_report(report):\n        data = original(report)\n        # pytest 9.2 stores a structured NodeId in _id. Its own report\n        # serializer uses the public nodeid string as the wire format.\n        if "_id" in data:\n            data["nodeid"] = str(data.pop("_id"))\n        return data\n\n    pytest_forked.serialize_report = serialize_report\n'
if hook not in text:
    assert "def pytest_configure(" not in text
    path.write_text(text + "\n\n" + hook)
PYFORKREPORT
  mkdir -p "$pytest_tmp"
  GRPC_PYTHON_DISABLE_ABSL_INIT_LOG=1 ENABLE_ISOLATED_ETCD_AND_NATS=0 \
  PYTHONPATH="$test_root$site_packages:${srcdir}/dynamo/components/src" \
    python -m pytest -s -o addopts='' --basetemp="$pytest_tmp/kserve-grpc" \
      tests/test_kserve_grpc.py || test_failure=1
  mkdir -p "$pytest_tmp"
  GRPC_PYTHON_DISABLE_ABSL_INIT_LOG=1 ENABLE_ISOLATED_ETCD_AND_NATS=0 \
  PYTHONPATH="$test_root$site_packages:${srcdir}/dynamo/components/src" \
    python -m pytest -s -o addopts='' --basetemp="$pytest_tmp/cancellation" \
      tests/cancellation || test_failure=1
  mkdir -p "$pytest_tmp"
  GRPC_PYTHON_DISABLE_ABSL_INIT_LOG=1 ENABLE_ISOLATED_ETCD_AND_NATS=0 \
  PYTHONPATH="$test_root$site_packages:${srcdir}/dynamo/components/src" \
    python -m pytest -s -o addopts='' --basetemp="$pytest_tmp/deprecated-nats" \
      tests/test_deprecated_enable_nats.py || test_failure=1
  # Run the same mock worker's decoder without the HTTP error envelope.
  PYTHONPATH="$test_root$site_packages:${srcdir}/dynamo/components/src" python - <<'PYMEDIA' || test_failure=1
import asyncio
import runpy

fixture = runpy.run_path("tests/test_http_server.py")
decode = fixture["_decode_request_videos"]
model = "test_model"
def parts(url):
    return fixture["_video_request"](model, url, False)["messages"][0]["content"]

asyncio.run(decode(parts(fixture["_valid_clip_data_url"]())))
print("Direct VP9 fixture decoding: PASS", flush=True)
PYMEDIA
  # Keep the video assertions and surface the Python cause of opaque HTTP errors.
  python - tests/test_http_server.py <<'PYVIDEO'
from pathlib import Path
import sys

path = Path(sys.argv[1])
text = path.read_text()
call = "            await _decode_request_videos(user_message)\n"
instrumented = (
    "            try:\n"
    "    " + call +
    "            except Exception:\n"
    "                import traceback\n"
    "                traceback.print_exc()\n"
    "                raise\n"
)
if instrumented not in text:
    assert text.count(call) == 1
    path.write_text(text.replace(call, instrumented, 1))
PYVIDEO
  mkdir -p "$pytest_tmp"
  GRPC_PYTHON_DISABLE_ABSL_INIT_LOG=1 ENABLE_ISOLATED_ETCD_AND_NATS=0 \
  PYTHONPATH="$test_root$site_packages:${srcdir}/dynamo/components/src" \
    python -m pytest -s -o addopts='' --basetemp="$pytest_tmp/http-server" \
      tests/test_http_server.py || test_failure=1
  mkdir -p "$pytest_tmp"
  # These cases exercise the optional AISimulate Python distribution itself:
  # every test in test_replay_ais_integration.py and the five AIS capacity
  # cases import aisimulate_core or its estimator fixture, and two replay
  # capacity cases normalize an AIS perf-model mocker configuration, which the
  # extension delegates to aisimulate_core.sdk. AISimulate has no Arch/AUR
  # provider and upstream requires it only on Python <3.14. The Rust
  # ais-forward-pass suite, the AIS helper unit tests and every other binding
  # test remain in scope; guarded AIS tests skip themselves as upstream intends.
  # Node IDs are relative to the repository rootdir chosen by pyproject.toml.
  local _ais_capacity=lib/bindings/python/tests/test_ais_capacity.py
  local _ais_replay=lib/bindings/python/tests/replay/test_replay_ais_capacity.py
  GRPC_PYTHON_DISABLE_ABSL_INIT_LOG=1 ENABLE_ISOLATED_ETCD_AND_NATS=0 \
  PYTHONPATH="$test_root$site_packages:${srcdir}/dynamo/components/src" \
    python -m pytest -s -o addopts='' --basetemp="$pytest_tmp/remainder" \
      --ignore=tests/replay/test_replay_ais_integration.py \
      --deselect "$_ais_capacity::test_session_passes_full_canonical_config_and_cached_prefix" \
      --deselect "$_ais_capacity::test_session_decode_preserves_stride_kv_and_verification_width" \
      --deselect "$_ais_capacity::test_session_rejects_cold_regression" \
      --deselect "$_ais_capacity::test_canonical_session_matches_native_static_query_oracle" \
      --deselect "$_ais_capacity::test_canonical_capacity_forwards_scheduler_options" \
      --deselect "$_ais_replay::test_automatic_capacity_roundtrip_and_unbounded_limits" \
      --deselect "$_ais_replay::test_explicit_capacity_skips_estimation_and_preserves_controls" \
      --ignore=tests/test_kserve_grpc.py \
      --ignore=tests/cancellation \
      --ignore=tests/test_deprecated_enable_nats.py \
      --ignore=tests/test_http_server.py tests || test_failure=1
  return "$test_failure"
}

package() {
  cd dynamo/lib/bindings/python
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 "${srcdir}/dynamo/LICENSE" "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
}

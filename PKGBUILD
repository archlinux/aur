# Maintainer: Daniel Kozak <kozzi11@gmail.com>

pkgname=mistral-vibe-system
_pkgname=mistral-vibe
pkgver=3.2.10
pkgrel=5
pkgdesc='Minimal CLI coding agent by Mistral (system dependencies)'
arch=('x86_64')
url='https://github.com/mistralai/mistral-vibe'
license=(Apache-2.0)
depends=(
    "python"
    "python-agent-client-protocol=1.1.0"
    "python-anyio"
    "python-authlib"
    "python-brotli"
    "python-cachetools"
    "python-certifi"
    "python-charset-normalizer"
    "python-croniter"
    "python-dateutil"
    "python-dotenv"
    "python-filelock"
    "python-gitpython"
    "python-giturlparse"
    "python-google-auth"
    "python-httpx2>=2.15.0"
    "python-jeepney"
    "python-joserfc"
    "python-jsonpatch"
    "python-jsonpointer"
    "python-keyring"
    "python-markdownify"
    "python-mcp"
    "python-mcp-types"
    "python-miniaudio"
    "python-mistralai"
    "python-mistralai-otel-observability"
    "python-mistralai-vibe-harness>=0.1.55"
    "python-opentelemetry-api"
    "python-opentelemetry-exporter-otlp"
    "python-opentelemetry-sdk"
    "python-opentelemetry-semantic-conventions"
    "python-pydantic"
    "python-pydantic-settings"
    "python-rfc8785"
    "python-secretstorage"
    "python-sentry_sdk"
    "python-setproctitle"
    "python-socksio"
    "python-tomlkit"
    "python-tree-sitter"
    "python-tree-sitter-bash"
    "python-truststore"
    "python-uuid-utils"
    "python-watchfiles"
    "python-websockets"
    "python-yaml"
    "uvicorn"
)
# Since 3.2.0 the Rust TUI ships the voice feature on Linux: the vendored
# miniaudio (compiled by vibe/cli-rust/build.rs) dlopens libasound or
# libpulse at runtime, so both are optional at run time and none is needed
# at build time.
optdepends=(
    "alsa-lib: voice dictation and read-aloud (ALSA)"
    "libpulse: voice dictation and read-aloud (PulseAudio)"
)
# Upstream switched from hatchling to a custom maturin-based build backend in
# v2.25.8: building the wheel now also compiles the Rust harness extension and
# the vibe-rs TUI, and links the Linux build with the zig cc shim. `python -m
# build` resolves the PEP 517 build requirements (maturin, ziglang) itself into
# an isolated venv; rustc and cargo come from the system toolchain.
makedepends=(
    "git"
    "patch"
    "python-build"
    "python-installer"
    "python-maturin"
    "python-ziglang"
    "rust>=1.97"
)
# check() runs the test suite with system python + pytest. Test-only deps
# (from pyproject.toml [dependency-groups] dev) are listed here; runtime
# deps come from depends=. pyte is only used by tests/e2e which is ignored.
checkdepends=(
    "python-httpx"
    "python-pyte"
    "python-pytest"
    "python-pytest-asyncio"
    "python-pytest-timeout"
    "python-pytest-xdist"
    "python-respx"
    "python-rich"
    "python-tomli-w"
)

options+=(!debug)

source=("git+${url}.git#tag=v${pkgver}"
    "001-mkdtemp-tmpdir.patch"
    "002-ziglang-version.patch"
    "003-maturin-version.patch"
    "004-sentry-include-local-vars.patch"
    "005-maturin-backend-tests.patch"
    "006-mcp-schema-titles.patch"
    "007-cargo-syntect.patch"
    "008-trusted-folders-stat.patch"
    "009-session-updates-stat.patch"
    "010-workspace-assets-stat.patch"
    "011-keyring-stat-check.patch"
    "013-session-reply-timing.patch"
    "014-sentry-sdk-3-compat.patch"
    "015-mcp-oauth-may-refresh.patch"
    "016-background-worker-isolated.patch"
    "017-acp-smoke-env-override.patch"
    "018-session-project-match-stat.patch"
)
b2sums=('6966498e78de75ea1c850628919d19f55eb7ac724f06f1d72ae4363a7d23ac6ef1515beef82bca0a53eb9cb524c22d9dfb9510c2997ff083c85238f7fd1d5c16'
        '1314820b33f2b638a2943225a4f20ee6b2132d2daff11765b4b5c637f3759929f9936db374ff8bc296338662789e965564853b4b4f6d3fbe63511ca4871068d4'
        '24d7f40b4ecac4770f28469edf4e686c282814251df12565447056c9a2da99d06616cf678a39747309a1e5c89a3903345a267e3b28abe444c5c74071c558b22f'
        '73458293346498cd6ee7e8670e4d9404bfb71e2786d460f6d6f454cb07fe835ea1fee9ef0969512b56780718742a23944260fa659b74ce01d44e295dcf10e61d'
        '8e2bfc172be765aefed238f3cf00f9369cf4df6855822a8e294ff44ec5dcb7f1f2c3ae2c19389c8ccd5a7d788b36ae1b48167a16ef11e6eb8e49a6674bda2d78'
        'a0ca92598cd054e0074e1204c78033483e3198e71a271f98609964c076181a9cecf62749ee6c87b4c954c0b9d4b498af64666d35246f3be8f3a6e294569e49b0'
        'af2b3b93ce41dbd39f5ae2dc6731ce15e6b5229abbe65c3565f9d982d60960e0cd8c2b7936465fcd4036e1f500dd8402ff1605d6a8c30dc25cb7c9ab0569c2bd'
        'f271f69a47d5f7690b98b81d611763e13fd24098cc10b5541080dfa523e86a9a793468825f7c18daa461f7edc16ab6ab18710a6fdbed5c6831f8f78a6e5c7224'
        '9f72dbcec57ae41fdad48ac8ccf2c50518b763af4cb1d91097dbb20c9e22143bd675ade8450a1bf973b8aa476eac1cc2df07507ff350b912b64b0274e65c6bda'
        '82fa04831c365e34617fd748dcbcf6581e20da57afe79199ed071786455ef8c5a8720a4004e44ef65d911eafa7041460150eeaaac080f36d26ad2ba511d8ae78'
        '1bc2b70530e6fdb518c6a474b0088f68c89e0a81b2ca6cf73b63f9ae23961dc0ce007c259775ade5a37e9d66dc2ed75da2fb2c27538f29b49d331c6e7f972c5d'
        '69361678169936935e09f0ecb78126feffbce7069a647bcaea1cfb44a365f7d8a49e1a340d28bf4bab57fdc88f8ca6e7e2d530dbc2474ba4e5e34bbc55f05d3a'
        '9b90f819b71bb118d4c7dcba48a90c598ae4895fb408ed423ae5721949f1791fed6f20d33596a9e5bee070f4fca6c2596d4bf4978ab6eed101b48c26bc7b322e'
        '2543213773f1bd4bf317199fe8a13f95e5eb3f4aed1587d0df45233b2e117e1cce7da3cdf6d59df19a8f065b355f09261ff92cb5c04725e61cacd7d09b3310fe'
        '505cefa078fb79044bd095ae0d24f2c4553919ae6686a011dd4e20c12dab68b67eb2a469843e27cb37d747557dc54caa00e1ed753fcfc1f70a0a179c418bfe26'
        '13dd87bf2942fa4d748b0936b6042aee2c0e0226e0aace5f0e661e8ec3ddc9be3f9150177e2522511a857eda83f67391564de7a23892ddc3c04f20947ff4f656'
        '0b788676c16fd6d306bf756c77b94940ce184351030fb054fa6626316d8f57885e27ea8f50a6c69eb988a56b46f3753c299f79a1bcdd2d25bbee2f53195b857c'
        'ba0a63622b4d714e86e3a6c580fe4a219bb07dfc01d45780c3daabbf60a428769f9150d2ebb1076cdc1e92843f7d104078077eccfa7f78226a3df99e70175d57'
)

prepare() {
    cd "$_pkgname"

    # 001: Drop dir="/tmp" from mkdtemp() calls in test infrastructure.
    # On Linux this pins test homes to /tmp (tmpfs on Arch), causing
    # "No space left on device" mid-suite. Without dir=, mkdtemp honors
    # TMPDIR which check() points to disk-backed /var/tmp.
    patch -p1 -i "$srcdir/001-mkdtemp-tmpdir.patch"

    # 002: Bump ziglang pin 0.16.0 -> 0.17.1 to match Arch's python-ziglang.
    patch -p1 -i "$srcdir/002-ziglang-version.patch"

    # 003: Bump maturin pin 1.14.1 -> 1.17.1 to match Arch's python-maturin.
    patch -p1 -i "$srcdir/003-maturin-version.patch"

    # 004: Remove include_local_variables=False from sentry init.
    # sentry-sdk 3.x renamed this option; keeping it raises TypeError.
    patch -p1 -i "$srcdir/004-sentry-include-local-vars.patch"

    # 005: Fix maturin backend tests for system python:
    # - Normalize argv[0] via os.path.basename (system maturin resolves to
    #   /usr/bin/maturin instead of bare "maturin")
    # - Bump ziglang test expectations 0.16.0 -> 0.17.1
    # - Reset _RUST_EXTRA_ENV cache between tests
    patch -p1 -i "$srcdir/005-maturin-backend-tests.patch"

    # 006: Drop "title" fields from MCP schema test expectations.
    # mcp 2.4.1 (Arch) vs 2.3.0 (pinned) no longer emits title fields.
    patch -p1 -i "$srcdir/006-mcp-schema-titles.patch"

    # 007: Switch syntect from onig to fancy-regex backend.
    # Required for building with system Rust toolchain.
    patch -p1 -i "$srcdir/007-cargo-syntect.patch"

    # 008: Python 3.14 changed pathlib.Path.is_dir()/exists() to suppress
    # all OSError subclasses (returning False) instead of raising for
    # permission errors and ENAMETOOLONG. The trusted-folders code relies
    # on OSError to detect unusable paths. Switch to path.stat() which
    # still raises, catching FileNotFoundError and NotADirectoryError to
    # preserve the "return False" behavior for missing paths.
    patch -p1 -i "$srcdir/008-trusted-folders-stat.patch"

    # 009: Python 3.14: pathlib.Path.resolve() no longer raises
    # RuntimeError/OSError for symlink loops (ELOOP) — it returns the
    # unresolved path. Add an explicit stat() call (which still raises
    # OSError/ELOOP) before resolve(), catching FileNotFoundError and
    # NotADirectoryError to preserve existing behavior for non-existent
    # paths and paths through files. Updated for v3.2.10 where
    # _resolved_path() gained a base_dir parameter.
    patch -p1 -i "$srcdir/009-session-updates-stat.patch"

    # 010: Same Python 3.14 resolve() ELOOP issue in workspace assets
    # invalidation. Add stat() before resolve(strict=False).
    patch -p1 -i "$srcdir/010-workspace-assets-stat.patch"

    # 011: Python 3.14: keyring's _ensure_path() uses path.exists() which
    # suppresses PermissionError, so an unreadable keyringrc.cfg is
    # silently treated as "no config file" instead of raising. Add an
    # explicit stat() check before calling keyring.get_keyring().
    # PermissionError propagates to has_keyring_backend() which catches
    # it via KEYRING_CONFIG_ERRORS.
    patch -p1 -i "$srcdir/011-keyring-stat-check.patch"

    # 013: Fix timing-sensitive test for dropped reply notices.
    # The test recorded the timestamp AFTER await inject() completed,
    # so the measured time included the inject duration. Under system
    # Python 3.14 + anyio 4.16 (vs pinned 4.15.1), event loop scheduling
    # changed and inject takes longer, pushing the recorded time past
    # the expected window. Move the recording before inject so it
    # captures when the notice was accepted, not when inject finished.
    patch -p1 -i "$srcdir/013-session-reply-timing.patch"

    # 014: sentry-sdk 3.x compatibility (Arch has 3.1.0, pinned is 2.73.0):
    # - _init: use _started flag instead of sentry_sdk.is_initialized()
    #   (3.x _Client.is_active() always returns True)
    # - Add data_collection to disable stack_frame_variables and
    #   frame_context_lines (3.x defaults enable both; 2.x used
    #   include_local_variables=False which no longer exists)
    # - Add LoggingIntegration(event_level=ERROR) to _acp_integrations()
    #   (3.x removed it from default integrations)
    # - _close_sentry: remove is_initialized() guard that can skip cleanup
    patch -p1 -i "$srcdir/014-sentry-sdk-3-compat.patch"

    # 015: mcp 2.4.1 (Arch) vs 2.3.0 (pinned): the SDK added bound_issuer/
    # bound_client_id checks to _may_refresh(). Tokens without those fields
    # (set directly by tests, or stored before the fields existed) have
    # bound_issuer=None, which makes the SDK skip the token refresh entirely
    # and send the original request with an expired token. Override
    # _may_refresh() to restore the 2.3.0 behavior.
    patch -p1 -i "$srcdir/015-mcp-oauth-may-refresh.patch"

    # 016: Use -I (isolated mode) instead of -P (safe_path) for the
    # background worker subprocess. -I implies -P plus -E (ignore env)
    # and -s (no user site), providing stronger isolation.
    patch -p1 -i "$srcdir/016-background-worker-isolated.patch"

    # 017: Allow VIBE_ACP_EXECUTABLE to override the vibe-acp binary path
    # in the ACP smoke tests. check() does not install the package
    # system-wide, so the entry-point script does not exist at
    # sysconfig's scripts directory (/usr/bin). check() generates a
    # wrapper script in $TMPDIR and points VIBE_ACP_EXECUTABLE at it.
    patch -p1 -i "$srcdir/017-acp-smoke-env-override.patch"

    # 018: Python 3.14: pathlib.Path.resolve() no longer raises
    # OSError/ELOOP for symlink loops — it returns the unresolved path.
    # ProjectFolders._canonical() relies on resolve() raising to exclude
    # unresolvable folders (symlink loops, embedded NUL) from project
    # matching. Add an explicit stat() call (which still raises
    # OSError/ELOOP) before resolve(), catching FileNotFoundError and
    # NotADirectoryError to preserve matching for non-existent paths.
    patch -p1 -i "$srcdir/018-session-project-match-stat.patch"


    export CARGO_HOME="${srcdir}/cargo-home"
    mkdir -p "$CARGO_HOME"

    cd "${srcdir}/${_pkgname}/vibe/cli-rust"
    cargo update -p aws-lc-rs --precise 1.20.0
    cargo update -p aws-lc-sys --precise 0.48.0
}

build() {
    cd "$_pkgname"

    export CARGO_HOME="${srcdir}/cargo-home"

    CFLAGS="$(sed -E 's/-flto(=[^ ]+)?/\-flto/g; s/-mtune=generic//g; s/-march=[^ ]+//g' <<<"$CFLAGS")"

    python -m build --wheel --no-isolation --outdir dist
}

check() {
    cd "$_pkgname"
    # The suite's scratch space must live on the build disk, in a place
    # that is neither inside a git checkout nor under $HOME.
    export TMPDIR="$(mktemp -d /var/tmp/mistral-vibe-check.XXXXXX)"

    # Make the source tree importable so `import vibe`, `import tests.stubs`
    # and the `pytest_vibe` plugin (loaded via -p in pyproject.toml addopts)
    # all resolve. This replaces `uv sync` which previously installed the
    # package in editable mode into an isolated venv.
    #
    # The mistralai_vibe_local_harness package ships a compiled Rust extension
    # (_native.abi3.so) that only exists inside the built wheel, not in the
    # source tree. Many test scripts spawn subprocesses with PYTHONPATH
    # pointing only at the source tree (e.g.
    # scripts/benchmark_app_server_startup.py sets PYTHONPATH=str(source)),
    # so adding a separate wheel directory to PYTHONPATH is not sufficient.
    # Symlink the wheel-extracted package into the source tree root instead;
    # this makes the module importable from any PYTHONPATH that includes the
    # source tree. The symlink is removed during cleanup below.
    local _whl=("dist/mistral_vibe-${pkgver}"-*.whl)
    mkdir -p "$TMPDIR/wheel"

    python -m zipfile -e "${_whl[0]}" "$TMPDIR/wheel/"

    rm -rf "$TMPDIR/wheel/vibe"

    ln -sfn "$srcdir/$_pkgname/vibe" \
        "$TMPDIR/wheel/vibe"

    ln -sfn "$TMPDIR/wheel/mistralai_vibe_local_harness" \
       "$srcdir/$_pkgname/mistralai_vibe_local_harness"


    export PYTHONPATH="$TMPDIR/wheel/:$srcdir/$_pkgname:${PYTHONPATH:-}"

    # The ACP smoke tests spawn the vibe-acp entry-point script resolved via
    # sysconfig.get_path("scripts") (/usr/bin on system python). That script
    # is only generated by `python -m installer` in package(), which has not
    # run yet. Generate an equivalent console-script wrapper and point the
    # patched-in VIBE_ACP_EXECUTABLE override (patch 017) at it. The wrapper
    # inherits PYTHONPATH from the test environment, so vibe.acp.entrypoint
    # resolves from the source tree.
    mkdir -p "$TMPDIR/wheel/bin"
    cat > "$TMPDIR/wheel/bin/vibe-acp" <<'EOF'
#!/usr/bin/python3
import sys
from vibe.acp.entrypoint import main
if __name__ == "__main__":
    sys.exit(main())
EOF
    chmod +x "$TMPDIR/wheel/bin/vibe-acp"
    export VIBE_ACP_EXECUTABLE="$TMPDIR/wheel/bin/vibe-acp"


    # The suite asserts on the English stderr text of failing coreutils
    export LC_MESSAGES=C

    # Run the suite headless, like upstream CI does.
    unset DISPLAY WAYLAND_DISPLAY


    local deselect=(
        --deselect tests/app_server/test_unified_permissions.py::test_git_bash_fixes_only_its_drive_and_temp_mounts
        --deselect tests/test_install_script.py::test_install_reports_missing_path_for_uv_tool_bin
        --deselect tests/test_install_script.py::test_install_fails_when_vibe_not_in_uv_tool_dir
        --deselect tests/test_install_script.py::test_install_pins_the_gil_build_of_python_314
        --deselect tests/test_install_script.py::test_install_seeds_a_managed_gil_python_when_the_pinned_request_fails
        --deselect tests/test_install_script.py::test_install_makes_uv_trust_the_system_certificate_store
        --deselect tests/test_install_script.py::test_install_keeps_an_explicit_uv_system_certs_choice
        --deselect tests/test_install_script.py::test_install_keeps_a_legacy_uv_native_tls_choice
        --deselect tests/test_install_script.py::test_update_detects_the_uv_tool_when_color_is_forced
        # The following tests require the package to be installed in
        # site-packages: they spawn subprocesses that ignore PYTHONPATH
        # (via -I isolated mode or by explicitly stripping it from env).
        # In the AUR check() environment the package is only importable
        # via PYTHONPATH, so these cannot pass.
        --deselect tests/app_server/test_left_turn_after_kill.py::test_a_killed_turn_whose_last_call_was_refused_reopens
        --deselect tests/app_server/test_sandbox_skills.py::test_a_sandbox_without_skills_of_its_own_needs_no_upload
        --deselect tests/scripts/perf/test_perf_shared.py::test_the_resident_minimum_idle_time_is_shortened_only_with_the_probe
    )

    # Run test suite in parallel, skip deselected and any e2e tests.
    # e2e tests are skipped in the AUR build as they require a specific environment
    # and are known to be flaky (timeout issues, TUI interaction, etc.)
    python -m pytest -n"${NPROC:-4}" --timeout=60 "${deselect[@]}" --ignore=tests/e2e
    # The tests spawn real runtimes whose plugin caches install read-only
    # files inside read-only directories; make the directories writable
    # again so the scratch tree can be removed.
    find "$TMPDIR" -type d -exec chmod u+w {} +
    # Remove the mistralai_vibe_local_harness symlink from the source tree
    # before discarding the wheel extraction it points into.
    #rm -f "$srcdir/$_pkgname/mistralai_vibe_local_harness"
    rm -rf "$TMPDIR"
}

package() {
    provides=("mistral-vibe=$pkgver")
    conflicts=('mistral-vibe' 'mistral-vibe-bin')
    cd "$_pkgname"
    # Pin the wheel to this pkgver: makepkg reuses the src tree across
    # updates, so a stale dist/*.whl from the previous version would
    # otherwise collide in python-installer with a FileExistsError.
    local _whl=("dist/mistral_vibe-${pkgver}"-*.whl)
    # The wheel ships entry_points.txt (vibe, vibe-acp, vibe-app-server):
    # python-installer generates the /usr/bin scripts, including /usr/bin/vibe,
    # which imports vibe.cli.launcher:main and execs the bundled vibe-rs TUI.
    python -m installer --destdir="$pkgdir" "${_whl[@]}"
}

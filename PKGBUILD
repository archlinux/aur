# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# Maintainer: Steve Holvoet <linux at steho dot be>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=ghidra-mcp
pkgver=7.2.0
pkgrel=1
pkgdesc="MCP server for Ghidra: a Ghidra extension with an HTTP API for reverse engineering, and the MCP bridge to it"
arch=(any)
url="https://github.com/bethington/ghidra-mcp"
license=(Apache-2.0)
# The bridge with the MCP SDK 2.x, Arch Linux's (mcp, mcp-types)
depends=(
  ghidra=12.2
  python
  python-mcp
  python-mcp-types
  python-pydantic
)
makedepends=(
  git
  gradle
  'java-environment>=25'
  python-build
  python-hatchling
  python-installer
  python-uv-dynamic-versioning
)
checkdepends=(
  python-pytest
  python-pytest-asyncio
  python-pytest-mock
  python-pytest-timeout
  python-requests
  python-requests-mock
  python-responses
  python-yaml
  uv
)
optdepends=('python-rich: coloured log output of the bridge')
conflicts=(ghidra-mcp-git)
source=("git+$url.git#tag=v$pkgver")
sha512sums=('68f45a34c025c36c0c6bfbf26f9b6d8c0212bdfee22e745868b1a53d2289ab589eee9e2fee37fb910a13cbaf7412700a44fc24b28fa8ad5212d8c37e242e4c52')
b2sums=('0528d714157f80c790d2090fb3f9e92c4a96e12ec2f8a88541e725be9dc1abc78c3d4779495fb5011b1772bddaac582fd247fb3f066290c12cff4373167448f5')

prepare() {
  cd "$pkgname" || exit
  # Python 3.14 (PEP 749): functools.wraps no longer copies an __annotations__ assigned after the
  # function was created, as registry.py does for the dynamic tools, so the wrapper of
  # _preserve_error_text loses them. The SDK then misses the ctx parameter: it leaks into every
  # dynamic tool's input schema, and the context (progress heartbeats) isn't passed. Upstream tests
  # up to Python 3.13. Nothing once upstream copies them itself.
  # upstream: none, still to be reported
  if ! grep -q 'wrapper.__annotations__ = dict' python/bridge_mcp_ghidra/server.py; then
    sed -i 's|^    wrapper\._ghidra_mcp_error_text = True$|    wrapper.__annotations__ = dict(fn.__annotations__)\n    wrapper._ghidra_mcp_error_text = True|' \
      python/bridge_mcp_ghidra/server.py
    grep -q 'wrapper.__annotations__ = dict' python/bridge_mcp_ghidra/server.py || exit
  fi
}

build() {
  cd "$pkgname" || exit

  # The extension, built against the installed Ghidra, whose version it takes: Ghidra only loads
  # extensions of its exact version. Offline, as it only needs Ghidra's own libraries (gson too).
  export GRADLE_USER_HOME="$srcdir/gradle"
  gradle --offline --no-daemon -PGHIDRA_INSTALL_DIR=/opt/ghidra buildExtension

  python -m build --wheel --no-isolation
}

check() {
  cd "$pkgname" || exit

  # The bridge's tests that don't need a running Ghidra (tests/unit), and its end-to-end tests
  # against a fake Ghidra (tests/offline), with the system's MCP SDK. The Java tests need
  # JUnit and Mockito from Maven Central, and most of them a running Ghidra.
  python -m venv --system-site-packages "$srcdir/test-env"
  "$srcdir/test-env/bin/python" -m installer dist/*.whl
  local deselect=(
    # These run ./gradlew, the Gradle wrapper, which downloads a prebuilt Gradle first (the package
    # builds with Arch's gradle)
    tests/unit/test_gradle_tasks.py::test_gradlew_tasks_lists_all_custom_tasks
    tests/unit/test_gradle_tasks.py::test_gradlew_deploy_task_order
    tests/unit/test_gradle_tasks.py::test_gradlew_verify_version_without_ghidra_dir
    tests/unit/test_gradle_tasks.py::test_gradlew_build_extension_dry_run
    tests/unit/test_gradle_tasks.py::test_gradlew_reads_version_from_pom
    # Compares the release's DEFAULT_BRANCH (main) with the clone's origin/HEAD, upstream's current
    # default branch (dev since after 7.0.0): it checks the remote, not the code
    tests/unit/test_ci_workflow_triggers.py::test_default_branch_constant_matches_git
  )
  "$srcdir/test-env/bin/python" -m pytest -o addopts='' -p no:cacheprovider \
    "${deselect[@]/#/--deselect=}" tests/unit tests/offline
}

package() {
  # The extension is built against the installed Ghidra: fail loudly if that isn't the
  # version the package pins, so a stray /opt/ghidra can't ship a broken extension.
  local ghidra_version
  ghidra_version=$(sed -n 's/^application\.version=//p' /opt/ghidra/Ghidra/application.properties)
  if [[ $ghidra_version != 12.2 ]]; then
    error "built against Ghidra ${ghidra_version}, but the package pins ghidra=12.2"
    return 1
  fi

  cd "$pkgname" || exit

  # An extension of the installation, for every user: Ghidra lists it as installed, and the plugin
  # only has to be enabled (File > Configure in the CodeBrowser)
  install -d "$pkgdir/opt/ghidra/Ghidra/Extensions"
  bsdtar -xf build/distributions/GhidraMCP-*.zip -C "$pkgdir/opt/ghidra/Ghidra/Extensions"

  # The bridge, with its command (bridge-mcp-ghidra)
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}

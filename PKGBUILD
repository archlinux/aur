# Maintainer: Christian Pfeiffer <cpfeiffer at rev-crew dot info>
# Maintainer: Steve Holvoet <linux at steho dot be>
# shellcheck disable=SC2034,SC2154
# shellcheck shell=bash

pkgname=ghidra-mcp-git
pkgver=7.0.0.rc.3.r132.g19c36f1
pkgrel=1
pkgdesc="MCP server for Ghidra: a Ghidra extension with an HTTP API for reverse engineering, and the MCP bridge to it (development version)"
arch=(any)
url="https://github.com/bethington/ghidra-mcp"
license=(Apache-2.0)
# The extension is built for the installed Ghidra, ghidra or ghidra-git, whose exact version only
# the build knows; the bridge with the MCP SDK 2.x, Arch Linux's (mcp, mcp-types)
depends=(
  ghidra
  python
  python-mcp
  python-mcp-types
  python-pydantic
)
makedepends=(
  git
  gradle
  'java-environment>=25'
  'java-environment<27'
  python-build
  python-hatchling
  python-installer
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
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("git+$url.git")
sha512sums=('SKIP')
b2sums=('SKIP')

pkgver() {
  cd "${pkgname%-git}" || exit
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${pkgname%-git}" || exit

  # The extension compiles against the installed Ghidra's class files: the JVM Gradle runs on
  # (JAVA_HOME, else the PATH) must be able to read their bytecode version. Checked first, so that a
  # too old default JDK fails with an error saying so rather than a cryptic one of javac.
  local _ghidra_jar _ghidra_major _java_bin _java_major
  _ghidra_jar=$(find /opt/ghidra -path '*/Framework/Generic/lib/Generic.jar' -print -quit)
  if [[ -z $_ghidra_jar ]]; then
    error "Ghidra's Generic.jar not found: is Ghidra installed at /opt/ghidra?"
    return 1
  fi
  _ghidra_major=$(javap -verbose -classpath "$_ghidra_jar" ghidra.framework.Application 2>/dev/null |
    awk '/major version:/ { print $3; exit }')
  if [[ ! $_ghidra_major =~ ^[0-9]+$ ]]; then
    error "Could not determine the class file version of Ghidra from $_ghidra_jar."
    return 1
  fi
  _java_bin=${JAVA_HOME:+$JAVA_HOME/bin/java}
  _java_bin=${_java_bin:-$(command -v java)}
  _java_major=$("$_java_bin" -version 2>&1 |
    awk -F'"' '/version/ { split($2, _v, "."); print _v[1]; exit }')
  if [[ ! $_java_major =~ ^[0-9]+$ ]]; then
    error "Could not determine the version of Java that Gradle will use."
    return 1
  fi
  msg2 "Ghidra's bytecode: major $_ghidra_major; the build's JVM: Java $_java_major"
  if ((_java_major + 44 < _ghidra_major)); then
    error "Gradle will run on Java $_java_major, but Ghidra's class files need a JDK that reads major $_ghidra_major."
    error "Select a compatible Java environment with archlinux-java before building again."
    return 1
  fi

  # Ghidra 12.3 (ghidra-git): Library is no longer a Namespace, so upstream's rename_external_location
  # can't assign getExternalLibrary() to one. It takes the location's own parent namespace instead,
  # which is what the call meant. Nothing on Ghidra 12.2, which upstream builds with.
  # upstream: none, ghidra-git's API, which upstream doesn't build with yet
  # Only where Library isn't a Namespace: getExternalLibrary returns a Library in 12.2 as well.
  local _sm_jar
  _sm_jar=$(find /opt/ghidra -name 'SoftwareModeling.jar' -print -quit)
  if [[ -n $_sm_jar ]] && ! javap -cp "$_sm_jar" ghidra.program.model.listing.Library 2>/dev/null |
    grep -q 'interface ghidra\.program\.model\.listing\.Library extends .*ghidra\.program\.model\.symbol\.Namespace'; then
    msg2 "Adapting SymbolLabelService to Ghidra 12.3's Library API"
    sed -i 's|Namespace extLibNamespace = extMgr\.getExternalLibrary(finalLibName);|Namespace extLibNamespace = finalExtLoc.getParentNameSpace();|' \
      src/main/java/com/xebyte/core/SymbolLabelService.java
  fi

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
  cd "${pkgname%-git}" || exit

  # The extension, built against the installed Ghidra, whose version it takes: Ghidra only loads
  # extensions of its exact version. Offline, as it only needs Ghidra's own libraries (gson too).
  export GRADLE_USER_HOME="$srcdir/gradle"
  gradle --offline --no-daemon -PGHIDRA_INSTALL_DIR=/opt/ghidra buildExtension

  python -m build --wheel --no-isolation
}

check() {
  cd "${pkgname%-git}" || exit

  # The bridge's tests that don't need a running Ghidra (tests/unit), and its end-to-end tests
  # against a fake Ghidra (tests/offline), with the system's MCP SDK. The Java tests need JUnit and
  # Mockito from Maven Central, and most of them a running Ghidra.
  rm -rf "$srcdir/test-env"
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
    # Compares the DEFAULT_BRANCH of the code with the clone's origin/HEAD, upstream's current
    # default branch: it checks the remote, not the code
    tests/unit/test_ci_workflow_triggers.py::test_default_branch_constant_matches_git
  )
  "$srcdir/test-env/bin/python" -m pytest -o addopts='' -p no:cacheprovider \
    "${deselect[@]/#/--deselect=}" tests/unit tests/offline
}

package() {
  cd "${pkgname%-git}" || exit

  # An extension of the installation, for every user: Ghidra lists it as installed, and the plugin
  # only has to be enabled (File > Configure in the CodeBrowser)
  install -d "$pkgdir/opt/ghidra/Ghidra/Extensions"
  bsdtar -xf build/distributions/GhidraMCP-*.zip -C "$pkgdir/opt/ghidra/Ghidra/Extensions"

  # The bridge, with its command (bridge-mcp-ghidra)
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}

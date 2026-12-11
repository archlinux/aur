# Maintainer: Steve Holvoet <linux@steho.be>
pkgname=ghidra-mcp-git
pkgver=7.0.0.rc.3.r119.g1a80932
pkgrel=1
pkgdesc="Production-ready Model Context Protocol server for Ghidra reverse engineering platform (latest git version)"
arch=('any')
url="https://github.com/bethington/ghidra-mcp"
license=('Apache-2.0')
depends=('ghidra' 'python' 'python-mcp' 'python-mcp-types' 'python-pydantic')
makedepends=('git' 'gradle' 'java-environment>=25' 'java-environment<27' 'python-build' 'python-hatchling' 'python-installer')
checkdepends=('python-pytest' 'python-pytest-asyncio' 'python-pytest-mock' 'python-pytest-timeout'
  'python-requests' 'python-requests-mock' 'python-responses' 'python-yaml' 'uv')
optdepends=('python-rich: coloured log output of the bridge')
provides=("${pkgname%-git}")
conflicts=("${pkgname%-git}")
source=("git+${url}.git")
sha256sums=('SKIP')

pkgver() {
  cd "${pkgname%-git}"
  git describe --long --tags --abbrev=7 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
}

prepare() {
  cd "${pkgname%-git}"

  # The extension compiles against the installed Ghidra's class files: the JVM Gradle runs on
  # (JAVA_HOME, else the PATH) must be able to read their bytecode version. Check upfront, so a
  # too-old default JDK fails with an actionable error instead of a cryptic javac one.
  local _ghidra_jar _ghidra_major _java_bin _java_major
  _ghidra_jar=$(find /opt/ghidra -path '*/Framework/Generic/lib/Generic.jar' -print -quit)
  if [[ -z $_ghidra_jar ]]; then
    error "Ghidra's Generic.jar not found: is Ghidra installed at /opt/ghidra?"
    return 1
  fi
  _ghidra_major=$(javap -verbose -classpath "$_ghidra_jar" ghidra.framework.Application 2>/dev/null |
    awk '/major version:/ { print $3; exit }')
  if [[ ! $_ghidra_major =~ ^[0-9]+$ ]]; then
    error "Could not determine the Ghidra class-file version from $_ghidra_jar."
    return 1
  fi
  _java_bin=${JAVA_HOME:+$JAVA_HOME/bin/java}
  _java_bin=${_java_bin:-$(command -v java)}
  _java_major=$("$_java_bin" -version 2>&1 |
    awk -F'"' '/version/ { split($2, _v, "."); print _v[1]; exit }')
  if [[ ! $_java_major =~ ^[0-9]+$ ]]; then
    error "Could not determine the Java version Gradle will use."
    return 1
  fi

  msg2 "Ghidra bytecode: major ${_ghidra_major}; build JVM: Java ${_java_major}"
  if (( _java_major + 44 < _ghidra_major )); then
    error "Gradle will run on Java ${_java_major}, but Ghidra's class files need a JDK that reads major ${_ghidra_major}."
    error "Select a compatible Java environment with archlinux-java before rebuilding."
    return 1
  fi

  # Ghidra 12.3 (ghidra-git): Library is no longer a Namespace, so upstream's
  # rename_external_location can't assign getExternalLibrary() to one. Rewrite it to the
  # location's own parent namespace, which is what the call meant. No-op on Ghidra 12.2,
  # where upstream's code compiles as-is, and once upstream adapts to the 12.3 API.
  local _sm_jar
  _sm_jar=$(find /opt/ghidra -name 'SoftwareModeling.jar' -print -quit)
  if [[ -n $_sm_jar ]] && javap -cp "$_sm_jar" ghidra.program.model.symbol.ExternalManager 2>/dev/null \
      | grep -q 'ghidra\.program\.model\.listing\.Library getExternalLibrary'; then
    msg2 "Patching SymbolLabelService for Ghidra 12.3's Library API"
    sed -i 's|Namespace extLibNamespace = extMgr\.getExternalLibrary(finalLibName);|Namespace extLibNamespace = finalExtLoc.getParentNameSpace();|' \
      src/main/java/com/xebyte/core/SymbolLabelService.java
  fi

  # Python 3.14 (PEP 749): functools.wraps no longer copies a post-hoc assigned
  # __annotations__ dict to the wrapper, and the bridge's _preserve_error_text
  # relies on exactly that. The SDK then loses sight of the ctx parameter: it
  # leaks into every dynamic tool's input schema, and context injection (progress
  # heartbeats) stops working. Upstream only tests Python <= 3.13. Drop the patch
  # once upstream carries the fix.
  if ! grep -q 'wrapper.__annotations__ = dict' python/bridge_mcp_ghidra/server.py; then
    msg2 "Patching _preserve_error_text for Python 3.14's functools.wraps"
    sed -i 's|^    wrapper\._ghidra_mcp_error_text = True$|    wrapper.__annotations__ = dict(fn.__annotations__)\n    wrapper._ghidra_mcp_error_text = True|' \
      python/bridge_mcp_ghidra/server.py
  fi
}

build() {
  cd "${pkgname%-git}"

  # The extension, built against the installed Ghidra, whose version it takes: Ghidra only loads
  # extensions of its exact version. Offline, as it only needs Ghidra's own libraries (gson too).
  export GRADLE_USER_HOME="$srcdir/gradle"
  gradle --offline --no-daemon -PGHIDRA_INSTALL_DIR=/opt/ghidra buildExtension

  # The bridge wheel. The development branch is built on the MCP SDK 2.x (mcp>=2.3.0,<3.0.0), the
  # same SDK extra's python-mcp ships, so the wheel runs on the system python-mcp.
  python -m build --wheel --no-isolation
}

check() {
  cd "${pkgname%-git}"

  # The bridge's tests that don't need a running Ghidra (tests/unit), and its end-to-end tests
  # against a fake Ghidra (tests/offline), on the system's MCP SDK. The Java tests need JUnit and
  # Mockito from Maven Central, and most of them a running Ghidra.
  rm -rf "$srcdir/test-env"  # a reused srcdir must not leak the previous run's console script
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
    # Compares the release's DEFAULT_BRANCH with the clone's origin/HEAD: it checks the remote,
    # not the code
    tests/unit/test_ci_workflow_triggers.py::test_default_branch_constant_matches_git
  )
  "$srcdir/test-env/bin/python" -m pytest -o addopts='' -p no:cacheprovider \
    "${deselect[@]/#/--deselect=}" tests/unit tests/offline
}

package() {
  cd "${pkgname%-git}"

  # An extension of the installation, for every user: Ghidra lists it as installed, and the plugin
  # only has to be enabled (File > Configure in the CodeBrowser)
  install -d "$pkgdir/opt/ghidra/Ghidra/Extensions"
  bsdtar -xf build/distributions/GhidraMCP-*.zip -C "$pkgdir/opt/ghidra/Ghidra/Extensions"

  # The bridge, on the system's python-mcp 2.x
  python -m installer --destdir="$pkgdir" dist/*.whl

  install -Dm644 README.md CHANGELOG.md -t "$pkgdir/usr/share/doc/$pkgname"
  install -Dm644 NOTICE -t "$pkgdir/usr/share/licenses/$pkgname"
}

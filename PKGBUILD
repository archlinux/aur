# Maintainer: Smoolak <smoolak@gmail.com>

pkgname=python-cel-python
_pkgname=cel-python
pkgver=0.5.0
_tagver=0.5
pkgrel=3
pkgdesc="Pure Python implementation of Google Common Expression Language"
arch=('any')
url="https://github.com/cloud-custodian/cel-python"
license=('Apache-2.0')
depends=(
    'python'
    'python-google-re2>=1.1.20240702'
    'python-jmespath>=1.0.1'
    'python-lark-parser>=1.2.2'
    'python-packaging'
    'python-pendulum>=3.1'
    'python-yaml>=6.0.2'
)
makedepends=(
    'python-build'
    'python-installer'
    'python-hatchling'
    'python-wheel'
)
checkdepends=(
    'python-colorama'
    'python-parse'
    'python-parse-type'
    'python-six'
    'python-pytest'
)
_archive="cel-python-$_tagver"
# Behave's public dependency chain requires an older uv_build. Run the
# pure Python test tools from pinned upstream sources only during check().
source=(
    "$pkgname-$pkgver.tar.gz::$url/archive/refs/tags/v$_tagver.tar.gz"
    'behave-1.3.3.tar.gz::https://github.com/behave/behave/archive/refs/tags/v1.3.3.tar.gz'
    'tag-expressions-11.0.1.tar.gz::https://github.com/cucumber/tag-expressions/archive/refs/tags/v11.0.1.tar.gz'
    'cucumber-expressions-20.2.0.tar.gz::https://github.com/cucumber/cucumber-expressions/archive/refs/tags/v20.2.0.tar.gz'
)
sha256sums=(
    'b370b2494e838a05e9a0d3bdabe045640fb2cc46c4fb9d853cb0559f513eeed9'
    '7cecc695c94c783e55413d70fefed644ab41fa9b477d6afbff8a6a66438c053b'
    'd24a53448ba6ce491b383adcce772d6fddb94fbadbcdc5944f9c1a0cae7d2ea9'
    'dedf783eaec14d024620bf6693710872b8edac03d050dd7f01bfaa5ad079444d'
)

prepare() {
    cd "$_archive"
    # Each runner needs a different Lark tree class. Keep a reference on
    # each environment so switching runners cannot change existing parsers.
    sed -i '
        /def __init__(self, tree_class:/,/^    @staticmethod/ {
            s/if CELParser.CEL_PARSER is None:/parser = CELParser.CEL_PARSER\n        if parser is None or parser.options.tree_class is not tree_class:/
            s/CELParser.CEL_PARSER = Lark(/parser = Lark(/
            /^            )$/a\            CELParser.CEL_PARSER = parser\n        self._parser = parser
        }
        /def parse(self, text:/,/def error_text(/s/CELParser.CEL_PARSER/self._parser/g
    ' src/celpy/celparser.py
    # Upstream 0.5.0 points the console script at a non-existent module.
    # The actual CLI entry point is defined in celpy.__main__.
    sed -i 's/cel_python:main/celpy.__main__:main/' pyproject.toml
}

build() {
    cd "$_archive"
    python -m build --wheel --no-isolation
}

check() {
    rm -rf "$srcdir/test-install"
    cd "$_archive"
    python -m installer --destdir="$srcdir/test-install" dist/*.whl
    local site_packages
    site_packages=$(python -c 'import site; print(site.getsitepackages()[0])')
    local staged="$srcdir/test-install$site_packages"
    local test_path="$staged:$srcdir/$_archive/src"

    # Run the complete unit suite against celpy from the built wheel. The source
    # path remains second only for the unshipped developer-only xlate helpers.
    PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
        PYTHONPATH="$test_path${PYTHONPATH:+:$PYTHONPATH}" \
        python -m pytest -c /dev/null -p no:cacheprovider \
        --rootdir="$srcdir/$_archive" -v tests \
        --deselect=tests/test_c7nlib.py::test_value_from
    # This parametrized test temporarily replaces the process-wide os.path
    # module. Pytest 9's terminal reporter now calls os.path.commonpath before
    # fixture teardown, so run it separately without that reporter.
    PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
        PYTHONPATH="$test_path${PYTHONPATH:+:$PYTHONPATH}" \
        python -m pytest -c /dev/null -p no:cacheprovider -p no:terminal \
        --rootdir="$srcdir/$_archive" tests/test_c7nlib.py::test_value_from

    # Upstream's module and documentation doctests are entirely offline.
    PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
        PYTHONPATH="$test_path${PYTHONPATH:+:$PYTHONPATH}" \
        python -m pytest -c /dev/null -p no:cacheprovider -v \
        --rootdir="$srcdir/$_archive" \
        --doctest-modules "$staged/celpy"
    PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
        PYTHONPATH="$test_path${PYTHONPATH:+:$PYTHONPATH}" \
        python -m pytest -c /dev/null -p no:cacheprovider -v \
        --rootdir="$srcdir/$_archive" \
        --doctest-glob='README.rst' README.rst
    PYTHONPATH="$test_path${PYTHONPATH:+:$PYTHONPATH}" \
        python -m doctest \
        docs/source/api.rst \
        docs/source/cli.rst \
        docs/source/index.rst \
        docs/source/integration.rst

    local runner="$srcdir/behave-1.3.3"
    runner+=":$srcdir/tag-expressions-11.0.1/python/src"
    runner+=":$srcdir/cucumber-expressions-20.2.0/python/src"
    # Exercise all shipped Behave scenarios with both upstream execution engines.
    PYTHONPATH="$test_path:$runner${PYTHONPATH:+:$PYTHONPATH}" \
        python -m behave --tags='not @wip' --tags='not @future' \
        -D env=arch -D runner=interpreted -D PYTHONPATH="$test_path" \
        --logging-level=CRITICAL -f progress
    PYTHONPATH="$test_path:$runner${PYTHONPATH:+:$PYTHONPATH}" \
        python -m behave --tags='not @wip' --tags='not @future' \
        -D env=arch -D runner=compiled -D PYTHONPATH="$test_path" \
        --logging-level=CRITICAL -f progress

    # tools/test_gherkinize.py requires generated CEL conformance protobuf
    # packages that are not published in the Arch repositories or AUR.

    # The two runner classes must coexist in the same Python process.
    PYTHONPATH="$staged" python -P - <<'PYTEST'
from celpy import CompiledRunner, Environment, InterpretedRunner
envs = [Environment(runner_class=runner) for runner in
        (InterpretedRunner, CompiledRunner, InterpretedRunner)]
for env in envs:
    assert env.program(env.compile("6 * 7")).evaluate({}) == 42
PYTEST

    # Representative calculator and JSON-query workflows through the wheel's
    # patched console entry point.
    local cli="$srcdir/test-install/usr/bin/cel-python"
    local result
    result=$(PYTHONPATH="$staged${PYTHONPATH:+:$PYTHONPATH}" \
        "$cli" -n '6 * 7')
    [[ "$result" == "42" ]]
    result=$(printf '%s\n' '{"account":{"balance":500},"withdrawal":125}' |
        PYTHONPATH="$staged${PYTHONPATH:+:$PYTHONPATH}" \
        "$cli" '.account.balance - .withdrawal')
    [[ "$result" == "375" ]]
}

package() {
    cd "$_archive"
    python -m installer --destdir="$pkgdir" dist/*.whl
    install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

# Maintainer: taotieren <admin@taotieren.com>

pkgname=python-kicadsmartnote
_name=${pkgname#python-}
pkgver=0.4.3
pkgrel=2
pkgdesc="Parametric engineering calculation and rich-text annotation widget system for KiCad 9/10"
provides=(${pkgname})
conflicts=(${pkgname})
arch=('any')
url="https://github.com/KK0571/KiCadSmartNote"
_pydeps=(
    pint
    sexpdata # AUR
    watchdog
)
depends=(
    pyside6
    'python'
    "${_pydeps[@]/#/python-}"
)
makedepends=(
    git
    'python-hatchling'
    'python-build'
    'python-installer'
    'python-setuptools'
    'python-wheel'
)
checkdepends=(
    python-pytest
    qt6-webengine
)
optdepends=(
    'kicad: Electronic schematic and printed circuit board (PCB) design tools'
)
license=('MIT')
source=("${_name}::git+${url}.git#tag=v$pkgver")
sha256sums=('2b2853ee9585bee8cf2315ee04cd53da292c1a9440619c417e7a080b3f5ee3f0')

prepare() {
    git -C "${srcdir}/${_name}" clean -dfx
}

build() {
    cd "${srcdir}/${_name}"
    python -m build --wheel --no-isolation
}

check() {
	cd "${srcdir}/${_name}"

    export PYTHONPATH="${srcdir}${PYTHONPATH:+:${PYTHONPATH}}"
    export QT_QPA_PLATFORM=offscreen
    pytest -x \
        --deselect tests/test_plugin_workflows.py::TestSchematicTitleDiscovery::test_resolve_from_kicad_common_history_english_and_chinese \
        --deselect tests/test_plugin_workflows.py::TestDockedMenuBarAndInstaller::test_pcm_zip_package_matches_kicad9_schema \
        --deselect tests/test_plugin_workflows.py::TestUpdateAndPasteSync::test_trigger_kicad_save_skips_clean_window_and_waits_for_mtime_on_dirty \
        --deselect tests/test_plugin_workflows.py::TestUpdateAndPasteSync::test_ipc_wake_and_idempotent_shutdown \
        --deselect tests/test_renderer.py::TestCardRenderer::test_complex_formula_and_5col_table_renders_under_150ms_at_4x
}

package() {
    cd "${srcdir}/${_name}"
    python -m installer --destdir="${pkgdir}" dist/*.whl
    install -vDm0644 *.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
    install -vDm0644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
}

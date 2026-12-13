# Maintainer: BANANASJIM <77719403+BANANASJIM@users.noreply.github.com>

pkgname=bitwig-agent
pkgver=0.7.0
pkgrel=2
pkgdesc='Thin MCP/CLI bridge and controller extension for Bitwig Studio'
arch=('any')
url='https://github.com/BANANASJIM/bitwig-agent'
license=('MIT' 'Apache-2.0')
depends=('python>=3.11' 'python-mcp>=2.3.0' 'python-mcp<3' 'python-mido>=1.3' 'python-mido<2'
         'python-pydantic>=2.12' 'python-pydantic<3' 'python-wcwidth>=0.3' 'python-wcwidth<1')
makedepends=('python-build' 'python-hatchling' 'python-installer')
checkdepends=('python-pytest' 'python-hypothesis' 'python-numpy' 'python-scipy' 'python-soundfile' 'librsvg')
optdepends=('bitwig-studio: native host; private APIs require exact-JAR-gated 6.1.4, 6.1.7 or 6.1.10, Linux evidence is bounded'
            'python-numpy: audio analyze'
            'python-scipy: audio analyze'
            'python-soundfile: audio analyze')
source=("${url}/releases/download/v${pkgver}/bitwig_agent-${pkgver}.tar.gz"
        "BitwigAgent-${pkgver}.bwextension::${url}/releases/download/v${pkgver}/BitwigAgent.bwextension")
noextract=("BitwigAgent-${pkgver}.bwextension")
sha256sums=('d59ada8c2c206acd4cdadf25e42180d33c4f72eddc5c1bc42a353acefae8ac48'
            '3d85d032c380017b03dc4bd67e1ab86e1ce2cd66740c8aa91884b482a4a69afa')

build() {
    cd "bitwig_agent-${pkgver}"
    python -m build --wheel --no-isolation
}

check() {
    cd "bitwig_agent-${pkgver}"
    # Stage metadata as well as modules without installing into the build host.
    rm -rf "${srcdir:?}/check-root"
    python -m installer --destdir="${srcdir}/check-root" dist/*.whl
    local purelib
    purelib=$(python -c 'import sysconfig; print(sysconfig.get_path("purelib"))')
    # 0.7.0 only (drop with the next release): these need music21 >= 10.5, which Arch lacks; later sdists skip them.
    local song_view=tests/test_song_view.py
    PATH="${srcdir}/check-root/usr/bin:${PATH}" PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="${srcdir}/check-root${purelib}" \
        python -m pytest -q --ignore=tests/test_aur_workflow.py --ignore=tests/test_release.py \
        --deselect "${song_view}::test_the_song_map_reads_tempo_meter_keys_sections_and_every_track" \
        --deselect "${song_view}::test_the_bar_grid_merges_equal_neighbours_with_layers_clip_refs_chords_and_onsets" \
        --deselect "${song_view}::test_an_unreadable_declared_key_is_unknown_not_empty" \
        --deselect "${song_view}::test_a_cut_note_list_and_an_unreadable_lane_make_the_source_incomplete" \
        --deselect "${song_view}::test_a_custom_scale_has_no_spec_and_a_silent_song_has_no_estimated_key" \
        --deselect "${song_view}::test_the_text_view_is_a_stable_read_only_rendering_of_the_records"
}

package() {
    cd "bitwig_agent-${pkgver}"
    python -m installer --destdir="${pkgdir}" dist/*.whl

    # Java bytecode is supplied upstream: no proprietary host JAR/JDK is bundled.
    # The user explicitly copies this asset; pacman never writes to user homes.
    install -Dm644 "${srcdir}/BitwigAgent-${pkgver}.bwextension" \
        "${pkgdir}/usr/share/${pkgname}/BitwigAgent.bwextension"
    install -Dm644 LICENSE "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    install -Dm644 THIRD_PARTY_NOTICE.md \
        "${pkgdir}/usr/share/licenses/${pkgname}/THIRD_PARTY_NOTICE.md"
    install -Dm644 third-party/GSON-LICENSE.txt \
        "${pkgdir}/usr/share/licenses/${pkgname}/GSON-LICENSE.txt"

    install -d "${pkgdir}/usr/share/doc/${pkgname}" \
        "${pkgdir}/usr/share/${pkgname}/skills"
    install -m644 ./*.md LICENSE "${pkgdir}/usr/share/doc/${pkgname}/"
    cp -r docs examples third-party "${pkgdir}/usr/share/doc/${pkgname}/"
    cp -r skills/bitwig-agent "${pkgdir}/usr/share/${pkgname}/skills/"
    ln -s "../../${pkgname}/skills" "${pkgdir}/usr/share/doc/${pkgname}/skills"
}

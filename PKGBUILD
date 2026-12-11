# Maintainer: Julian Reyes <contacto@julianreyes.co>
# Contributor: Roald Clark <roaldclark@gmail.com>

pkgname=krita-ai-diffusion
pkgver=2.0.0beta
_tag=v2.0.0-beta
pkgrel=1
pkgdesc="Streamlined interface for generating images with AI in Krita. Inpaint and outpaint with optional text prompt, no tweaking required"
arch=('any')
url="https://github.com/Acly/krita-ai-diffusion"
license=('GPL-3.0-or-later')
depends=(
    'krita'
    'python-pyqt6'
    'qt6-imageformats'
)
makedepends=(
    'git'
    'git-lfs'
    'uv'
)
checkdepends=(
    'openssl'
)
install=krita-ai-diffusion.install
source=("${pkgname}::git+${url}.git#tag=${_tag}"
        "disable-self-update.patch")
sha256sums=('7e2bd7592dffa039e7a39362dc2b5d45b9d659a1c63bad9e47efefeeffbb2312'
            'a96809961a030a55159c60b8664897dd7cc50a96cb8f4d3c497fdff908910084')

# If `git lfs install` was run before, `makepkg` may error
# Set this env var to resolve
export GIT_LFS_SKIP_SMUDGE=1

prepare() {
    # The plugin itself will run inside Krita's embedded Python,
    # and only has access to the Python standard library and Qt
    cd "${srcdir}/${pkgname}"
    # pacman owns the plugin files, so the built-in updater cannot write them
    patch -Np1 -i ../disable-self-update.patch
    git submodule update --init --recursive
    git lfs install --local
    git remote add network-origin "${url}.git"
    git lfs fetch network-origin
    git lfs checkout
    uv venv --python 3.12 .venv
    source .venv/bin/activate
    uv pip install -r requirements.txt
}

build() {
    cd "${srcdir}/${pkgname}"
    source .venv/bin/activate
    python scripts/package.py
}

check() {
    cd "${srcdir}/${pkgname}"
    source .venv/bin/activate
    if [[ $(vercmp "${pkgver}" "1.21.0") -gt 0 ]]; then
        python scripts/download_models.py --minimal scripts/downloads
    else
        python scripts/download_models.py --minimal scripts/docker/downloads
    fi
    python -m pytest tests/test_server.py -vs --test-install
    python -m pytest tests -vs --ci
}

package() {
    cd "${srcdir}/${pkgname}"/scripts/.package
    install -d -m 755 "${pkgdir}"/usr/share/krita/pykrita/
    cp -r {ai_diffusion,ai_diffusion.desktop} "${pkgdir}"/usr/share/krita/pykrita/
    install -D -m 644 ai_diffusion/ai_diffusion.action -t "${pkgdir}"/usr/share/krita/actions/
}

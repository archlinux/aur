# Maintainer: TheAssFoundation <356856693+TheAssFoundation@users.noreply.github.com>
pkgname=bark-and-bake
pkgver=0.r37.g07e5ab2
pkgrel=1
pkgdesc='Local image-to-3D workspace for separately installed AMD ROCm models and backends'
arch=('any')
url='https://github.com/TheAssFoundation/BarkAndBake'
license=('GPL-3.0-only' 'MIT' 'Apache-2.0')
depends=('bash' 'coreutils' 'python' 'python-anyio' 'python-audioop-lts'
         'python-brotli' 'python-fastapi' 'python-fsspec'
         'python-groovy' 'python-hf-gradio' 'python-httpx' 'python-httpx2'
         'python-huggingface-hub' 'python-jinja' 'python-markupsafe' 'python-numpy'
         'python-orjson' 'python-packaging' 'python-pandas' 'python-pillow'
         'python-pydantic' 'python-pydub' 'python-python-multipart' 'python-pytz'
         'python-pyyaml' 'python-safehttpx>=0.2' 'python-scipy'
         'python-semantic-version' 'python-starlette' 'python-tomlkit'
         'python-typer' 'python-typing_extensions' 'systemd' 'uvicorn')
optdepends=('blender: optional TRELLIS.2 geometry finishing'
            'libnotify: desktop completion notifications')
_commit=07e5ab2cb5efd6df96788eb7b1ef418a6da7f793
_gradio=6.32.0
_gradio_client=2.7.2
source=("bark-and-bake-07e5ab2.tar.gz::https://codeload.github.com/TheAssFoundation/BarkAndBake/tar.gz/$_commit"
        "https://files.pythonhosted.org/packages/fd/a1/b9fd9e9ca76ebb88ae503a2383661bbb3a37db87f51a457fcc6090e3d974/gradio-$_gradio-py3-none-any.whl"
        "https://files.pythonhosted.org/packages/b5/56/ce1104ac287709af37628c4bd3b24f0e78c925facda3dc8915d10b787846/gradio_client-$_gradio_client-py3-none-any.whl"
        'gradio-httpx2.patch' 'gradio-mcp-v2.patch'
        'bark-and-bake' 'README.Arch')
noextract=("gradio-$_gradio-py3-none-any.whl"
           "gradio_client-$_gradio_client-py3-none-any.whl")
sha256sums=('9c0ca95fed5d975b0172a2bcc966b766489bfca2bda8e50305292d14e891a50c'
            '0d5170c3dfa445ee932979ecf0abac43a3814b603868d4d2c6efec5b5605372c'
            '12c9d2d940df28eb8dce58eef61f5e808265ad87bbbca53704d1330aa701e5e2'
            'd145cec8a819e9b10e55d1092ee4ddf7d0b2f9f114afc25db9415e09d5b29152'
            '7ec3d386d4bfee117a5e6983d90df7133aa0764a0ab5e2271ad6d84507b1338e'
            '6ce5c9dd552576b5f31caac24ceec9fd4116027127273b451f833175eb22c9a6'
            '37797d28c0c60a6196a933a0237cbf13bfb2930eaf931564445e07335de1c7da')

prepare() {
    python -m zipfile -e "gradio-$_gradio-py3-none-any.whl" gradio-runtime
    python -m zipfile -e "gradio_client-$_gradio_client-py3-none-any.whl" gradio-runtime
    cd gradio-runtime
    # Arch compatibility backports also used in python-gradio: upstream #13920 and #13921.
    patch --fuzz=0 -Np1 -i "$srcdir/gradio-httpx2.patch"
    patch --fuzz=0 -Np1 -i "$srcdir/gradio-mcp-v2.patch"
}

check() {
    cd "BarkAndBake-$_commit"
    GRADIO_ANALYTICS_ENABLED=False GRADIO_TEMP_DIR="$srcdir/test-cache" \
        PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$srcdir/gradio-runtime" \
        python -m unittest discover -s tests -q
}

package() {
    cd "BarkAndBake-$_commit"
    install -d "$pkgdir/usr/lib/$pkgname" "$pkgdir/usr/share/doc/$pkgname"
    cp -r bark_and_bake hy3dpaint scripts tools "$pkgdir/usr/lib/$pkgname/"
    cp -r "$srcdir/gradio-runtime" "$pkgdir/usr/lib/$pkgname/"
    install -Dm755 "$srcdir/bark-and-bake" "$pkgdir/usr/bin/bark-and-bake"
    install -Dm644 LICENSES/GPL-3.0-only.txt "$pkgdir/usr/share/licenses/$pkgname/GPL-3.0-only.txt"
    install -Dm644 "$srcdir/gradio-runtime/gradio-$_gradio.dist-info/licenses/LICENSE" \
        "$pkgdir/usr/share/licenses/$pkgname/Gradio-LICENSE"
    install -Dm644 "$srcdir/README.Arch" "$pkgdir/usr/share/doc/$pkgname/README.Arch"
    cp -r README.md docs patches "$pkgdir/usr/share/doc/$pkgname/"
}

# Maintainer: marmis <tiagodepalves@gmail.com>
# Contributor: "marmis" Tiago de Paula <tiagodepalves@gmail.com>
# Contributor: envolution
# Contributor: Michał Wojdyła < micwoj9292 at gmail dot com >
# Contributor: Luis Martinez <luis dot martinez at disroot dot org>

pkgname=python-speechrecognition
pkgdesc='Speech recognition module for Python, supporting several engines and APIs'
pkgver=3.19.0
pkgrel=1
url='https://github.com/Uberi/speech_recognition'
arch=(any)
license=('BSD-3-Clause')
checkdepends=(
  'python-pytest'
  'python-pytest-randomly'
  'python-respx'
  'python-numpy'
  'python-pytest-httpserver'
  'python-pocketsphinx' # test_recognition.py
  'python-httpx' # whisper_api/ tests
  'python-openai' # test_openai.py
  'python-groq' # test_groq.py
  'python-google-cloud-speech' # test_google_cloud.py
  'python-cryptography' # test_google_cloud.py
)
makedepends=(
  'python-build'
  'python-installer'
  'python-setuptools'
  'python-wheel'
)
depends=(
  'flac'
  'python'
  'python-audioop-lts'
  'python-standard-aifc'
  'python-typing_extensions'
)
optdepends=(
  'python-pluggy: recognizer plugin API'
  'python-pyaudio: required for microphone input'
  'python-librosa: required for audio split'
  'python-pocketsphinx: CMU Sphinx backend (local)'
  'python-google-cloud-speech: Google Cloud Speech-to-Text backend'
  'python-google-api-core: required for Google Cloud Speech-to-Text'
  'python-nemo-toolkit: NVIDIA NeMo ASR backend (local)'
  'python-tensorflow: Tensorflow backend (local)'
  'python-vosk: Vosk backend (local)'
  'python-tqdm: required for Vosk backend'
  'python-whisper: OpenAI Whisper backend (local)'
  'python-faster-whisper: Faster Whisper backend (local)'
  'python-numpy: required for local Whisper and audio split'
  'python-pytorch: required for local Whisper'
  'python-soundfile: required for local Whisper'
  'python-openai: OpenAI Whisper API backend'
  'python-groq: Groq Whisper API backend'
  'python-requests: AssemblyAI Speech-to-Text backend'
  'python-boto3: Amazon Lex and Amazon Transcribe backends'
  'python-botocore: required for Amazon Transcribe'
  'python-cohere: Cohere API backend'
)
source=("${pkgname}-${pkgver}.tgz::${url}/archive/refs/tags/${pkgver}.tar.gz")
b2sums=('0f093865bc123f08da44f9b032f60d0a16ce84cefc4e5036b1adb8c6ddb647cf825e79fee6665f2a25f9be02d3942c76ec0ddbe7e435ba56c1e4d4a121f7df72')

build() {
  cd "speech_recognition-${pkgver}"

  # Remove packaged FLAC binaries in favor of the Arch Linux package.
  rm -v speech_recognition/flac-* LICENSE-FLAC.txt
  sed -i 's/, "LICENSE-FLAC.txt"//' pyproject.toml

  python -m build --wheel --no-isolation
}

check() {
  cd "speech_recognition-${pkgver}"

  python -m pytest \
    --doctest-modules speech_recognition/recognizers/ \
    --ignore tests/recognizers/test_vosk.py \
    tests/
}

package() {
  cd "speech_recognition-${pkgver}"

  python -m installer --destdir="${pkgdir}" dist/*.whl

  install -vD -t "${pkgdir}/usr/share/licenses/${pkgname}/" -m644 LICENSE*
}

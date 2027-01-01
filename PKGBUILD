# Maintainer: Mohamed Amine Zghal (medaminezghal) <medaminezghal at outlook dot com>

_name0=livekit-agents
_name1=livekit-plugins
_plugins=(openai aircaps anam anthropic assemblyai asyncai atmee avatario avatartalk aws azure baseten bey bithuman bland boson-ai boson-avatar breezeblue cambai cartesia cerebras clova deepgram did elevenlabs fal finesse fireworksai fishaudio fonadalabs gladia gnani google gradium groq hamming hume inworld kalpa keyframe langchain lemonslice liveavatar lmnt lokutor meta microsoft-ai minimal minimax mistralai murf nabrah neuphonic nltk nvidia perplexity phonic plivo polyai protoface resemble reson8 respeecher rime rtzr runway sarvam silero silma simli simplismart smallestai soniox speechify speechmatics spitch stepfun synthesia tavus telnyx thunderphone turn-detector typecast typesafe ultravox upliftai vakyam vlmrun xai zoom-ai)
pkgbase=python-$_name0
pkgname=(python-$_name0 ${_plugins[@]/#/python-$_name1-})
pkgver=1.9.8
pkgrel=1
_plugins_pkgdesc=('Agent Framework plugin for services from OpenAI.'
                  'Agent Framework plugin for AirCaps AI speech-to-text.'
                  'Agent Framework plugin for anam.'
                  'Agent Framework plugin for services from Anthropic.'
                  'Agent Framework plugin for AssemblyAI.'
                  'LiveKit Agents Plugin for AsyncAI.'
                  'LiveKit Agents plugin for Atmee avatars.'
                  'Agent Framework plugin for Avatario.'
                  'Agent Framework plugin for AvatarTalk.'
                  'LiveKit Agents Plugin for services from AWS.'
                  'Agent Framework plugin for services from Azure.'
                  'Agent Framework plugin for Baseten.'
                  'Agent Framework plugin for services from Beyond Presence.'
                  'LiveKit Agents plugin for bitHuman real-time avatars (Essence 2, Expression 2).'
                  'LiveKit Agents Plugin for Bland.'
                  'Agent Framework plugin for Boson realtime models.'
                  'Agent Framework plugin for Boson Higgs Audio-Driven Avatar.'
                  'LiveKit Agents plugin for BreezeBlue text-to-speech.'
                  'LiveKit Agents plugin for Camb.ai TTS.'
                  'LiveKit Agents Plugin for Cartesia.'
                  'Cerebras inference plugin for LiveKit Agents.'
                  'LiveKit Agents Plugin for LINE Clova STT.'
                  "Agent Framework plugin for services using Deepgram's API."
                  'Agent Framework plugin for D-ID avatar.'
                  "Agent Framework plugin for voice synthesis with ElevenLabs' API."
                  'fal plugin template for LiveKit Agents.'
                  'LiveKit Agents Plugin for Finesse.'
                  'LiveKit Agents Plugin for Fireworks AI.'
                  "Agent Framework plugin for voice synthesis, speech recognition and realtime conversation with Fish Audio's API."
                  'LiveKit Agents Plugin for FonadaLabs.'
                  "Agent Framework plugin for services using Gladia's API."
                  'LiveKit Agents plugin for Gnani Vachana speech AI — STT & TTS for Indian languages.'
                  'Agent Framework plugin for services from Google Cloud.'
                  'Agent Framework plugin for Gradium.'
                  'Groq inference plugin for LiveKit Agents.'
                  'Monitoring plugin for exporting LiveKit AgentSession call review payloads to Hamming.'
                  'Hume audio decisions plugin for LiveKit agents.'
                  "Agent Framework plugin for voice synthesis and speech-to-text with Inworld's API."
                  'Agent Framework plugin for Kalpa text-to-speech.'
                  'Agent Framework plugin for Keyframe Labs avatars.'
                  'LangChain/LangGraph plugin for LiveKit agents.'
                  'Agent Framework plugin for LemonSlice.'
                  'Agent Framework plugin for LiveAvatar.'
                  'LMNT TTS plugin for LiveKit agents.'
                  'Lokutor speech-to-text and text-to-speech plugin for LiveKit agents.'
                  'Meta Muse Voice Transcribe and Muse Realtime Voice plugin for LiveKit Agents.'
                  'Microsoft AI speech-to-text, text-to-speech, and decision plugin for LiveKit Agents.'
                  'Minimal plugin template for LiveKit Agents.'
                  'LiveKit Agents Plugin for services from AWS.'
                  'LiveKit Agents Plugin for services from Mistral AI.'
                  'LiveKit Agents Plugin for Murf.'
                  'LiveKit Agents plugin for Nabrah Arabic speech-to-text.'
                  'Neuphonic inference plugin for LiveKit Agents.'
                  'Agent Framework plugin for NLTK-based text processing.'
                  'LiveKit Agents Plugin for services from nvidia.'
                  'Perplexity LLM plugin for LiveKit Agents.'
                  'Agent Framework plugin for services from Phonic.'
                  'LiveKit Agents Plugin for Plivo.'
                  'Agent Framework plugin for PolyAI Dialog-RSN-1 (realtime model).'
                  'Agent Framework plugin for Protoface avatar.'
                  'LiveKit Agents Plugin for Resemble AI.'
                  'Agent Framework plugin for Reson8 speech-to-text with server-side turn detection.'
                  'LiveKit Agents Plugin for Respeecher.'
                  'LiveKit Agents Plugin for Rime.'
                  'Agent Framework plugin for RTZR Streaming STT.'
                  'Agent Framework plugin for Runway Characters Avatar.'
                  "Agent Framework plugin for services using Sarvam.ai's API."
                  'Agent Framework Plugin for Silero.'
                  'SILMA TTS plugin for LiveKit Agents.'
                  'Agent Framework plugin for Simli.'
                  "Agent Framework plugin for services using SimpliSmart's API."
                  'Agent Framework plugin for speech synthesis and recognition with Smallest AI.'
                  "Agent Framework plugin for services using Soniox's API."
                  "Agent Framework plugin for voice synthesis with Speechify's API."
                  'Agent Framework plugin for Speechmatics.'
                  'spitch plugin template for LiveKit Agents.'
                  'StepFun (阶跃星辰) speech plugin for LiveKit Agents.'
                  'LiveKit Agents plugin for Synthesia interactive avatars.'
                  'Agent Framework plugin for Tavus.'
                  'Telnyx implementation for LiveKit Agents.'
                  'Agent Framework plugin for ThunderPhone voice agents (speech-to-speech realtime model).'
                  'End of utterance detection for LiveKit Agents.'
                  'Typecast TTS plugin for LiveKit Agents - High-quality, emotionally expressive text-to-speech.'
                  'Agent Framework plugin for TypeSafe Jev decision models.'
                  'Agent Framework plugin for services from Ultravox.'
                  'Agent Framework plugin for speech synthesis with the Uplift AI.'
                  'LiveKit Agents plugin for Vakyam AI TTS (Raaga 1) — Indian-language text-to-speech.'
                  'Agent Framework plugin for VLM Run realtime vision models and System One decisions.'
                  'Agent Framework plugin for xAI.'
                  'Agent Framework plugin for Zoom Voice Agent (speech-to-speech), Zoom Scribe (speech-to-text), Zoom TTS (text-to-speech) and Zoom Decisions.')
arch=('x86_64' 'aarch64')
_repo='https://github.com/livekit/agents'
license=('Apache-2.0')
depends=('python'
         'python-certifi'
         'python-livekit'
         'python-livekit-api'
         'python-livekit-protocol'
         'python-livekit-local-inference'
         'python-livekit-blingfire'
         'python-protobuf'
         'python-pyjwt'
         'python-psutil'
         'python-aiohttp'
         'python-typing_extensions'
         'python-docstring-parser'
         'python-colorama'
         'python-av'
         'python-numpy'
         'python-pydantic'
         'python-nest-asyncio'
         'python-opentelemetry-api'
         'python-opentelemetry-sdk'
         'python-opentelemetry-exporter-otlp'
         'python-opentelemetry-instrumentation-logging'
         'python-prometheus_client'
         'python-openai'
         'python-httpx2'
         'python-aiofiles'
         'python-json_repair'
         'python-pyyaml'
         'python-typer'
         'python-click'
         'python-sounddevice'
         'python-watchfiles'
         'python-anthropic'
         'python-aiobotocore'
         'python-aws_sdk_transcribe_streaming'
         'python-smithy-http'
         'python-awscrt'
         'python-azure-cognitiveservices-speech'
         'python-bithuman'
         'python-pillow'
         'python-msgpack'
         'python-pydub'
         'python-fal-client'
         'python-websockets'
         'python-google-auth'
         'python-google-cloud-speech'
         'python-google-cloud-texttospeech'
         'python-google-genai'
         'python-langchain-core'
         'python-langgraph'
         'python-langsmith'
         'python-dotenv'
         'python-mistralai'
         'python-nltk'
         'nltk-data'
         'python-grpcio'
         'python-nvidia-riva-client'
         'python-phonic'
         'python-rime-api'
         'python-onnxruntime'
         'python-speechify-api'
         'python-speechmatics-agent-stt'
         'python-speechmatics-rt'
         'python-speechmatics-voice'
         'python-spitch'
         'python-transformers'
         'python-jinja'
         'python-socketio')
aircaps=('python-livekit-agents')
anam=('python-livekit-agents')
anthropic=('python-livekit-agents' 'python-anthropic' 'python-httpx2')
assemblyai=('python-livekit-agents')
asyncai=('python-livekit-agents' 'python-aiohttp')
atmee=('python-livekit-agents')
avatario=('python-livekit-agents')
avatartalk=('python-livekit-agents')
aws=('python-livekit-agents' 'python-aiobotocore' 'python-aws_sdk_transcribe_streaming' 'python-smithy-http' 'python-awscrt' 'python-aws-sdk-bedrock-runtime: realtime' 'python-aws-sdk-signers: realtime' 'python-boto3: realtime')
azure=('python-livekit-agents' 'python-livekit-plugins-openai' 'python-azure-cognitiveservices-speech' 'python-httpx2' 'python-azure-ai-voicelive: realtime' 'python-aiohttp: realtime' 'python-azure-identity: realtime')
baseten=('python-livekit-agents' 'python-livekit-plugins-openai' 'python-aiohttp' 'python-livekit' 'python-httpx2')
bey=('python-livekit-agents')
bithuman=('python-livekit-agents' 'python-bithuman' 'python-pillow')
bland=('python-livekit-agents')
boson_ai=('python-livekit-agents' 'python-livekit-plugins-openai')
boson_avatar=('python-livekit-agents' 'python-aiohttp')
breezeblue=('python-livekit-agents' 'python-aiohttp')
cambai=('python-livekit-agents' 'python-google-auth: vertex')
cartesia=('python-livekit-agents')
cerebras=('python-livekit-agents' 'python-numpy' 'python-livekit-plugins-openai' 'python-openai' 'python-httpx2' 'python-msgpack')
clova=('python-livekit-agents' 'python-pydub')
deepgram=('python-livekit-agents' 'python-numpy')
did=('python-livekit-agents')
elevenlabs=('python-livekit-agents' 'python-numpy')
fal=('python-livekit-agents' 'python-fal-client')
finesse=('python-livekit-agents' 'python-aiohttp')
fireworksai=('python-livekit-agents')
fishaudio=('python-livekit-agents' 'python-numpy' 'python-livekit-plugins-openai' 'python-msgpack')
fonadalabs=('python-livekit-agents' 'python-aiohttp')
gladia=('python-livekit-agents' 'python-numpy' 'python-aiohttp')
gnani=('python-livekit-agents' 'python-numpy' 'python-websockets')
google=('python-google-auth' 'python-google-cloud-speech' 'python-google-cloud-texttospeech' 'python-google-genai' 'python-livekit-agents' 'python-httpx2' 'python-websockets')
gradium=('python-livekit-agents' 'python-aiohttp' 'python-livekit')
groq=('python-livekit-agents' 'python-numpy' 'python-livekit-plugins-openai' 'python-aiohttp' 'python-livekit' 'python-httpx2')
hamming=('python-livekit-agents' 'python-aiohttp')
hume=('python-aiohttp' 'python-livekit-agents')
inworld=('python-livekit-agents')
kalpa=('python-livekit-agents')
keyframe=('python-livekit-agents')
langchain=('python-livekit-agents' 'python-langchain-core' 'python-langgraph' 'python-langsmith')
lemonslice=('python-livekit-agents' 'python-pillow')
liveavatar=('python-livekit-agents')
lmnt=('python-livekit-agents')
lokutor=('python-livekit-agents')
meta=('python-livekit-agents')
microsoft_ai=('python-livekit-agents' 'python-aiohttp' 'python-dotenv')
minimal=('python-livekit-agents')
minimax=('python-livekit-agents' 'python-numpy')
mistralai=('python-livekit-agents' 'python-mistralai' 'python-websockets')
murf=('python-livekit-agents')
nabrah=('python-livekit-agents' 'python-aiohttp')
neuphonic=('python-livekit-agents')
nltk=('python-livekit-agents' 'python-nltk' 'nltk-data')
nvidia=('python-grpcio' 'python-livekit-agents' 'python-nvidia-riva-client' 'python-numpy: personaplex' 'python-sphn: personaplex')
openai=('python-livekit-agents' 'python-numpy' 'python-pillow' 'python-openai' 'python-websockets' 'python-httpx2' 'python-google-auth: vertex')
perplexity=('python-livekit-agents' 'python-livekit-plugins-openai' 'python-httpx2')
phonic=('python-livekit-agents' 'python-websockets' 'python-aiohttp' 'python-phonic')
plivo=('python-livekit-agents')
polyai=('python-livekit-agents' 'python-numpy' 'python-livekit-plugins-openai')
protoface=('python-livekit-agents')
resemble=('python-livekit-agents')
reson8=('python-livekit-agents')
respeecher=('python-livekit-agents' 'python-aiohttp')
rime=('python-livekit-agents' 'python-numpy' 'python-protobuf' 'python-rime-api' 'python-rimelabs-sdk: realtime and stt')
rtzr=('python-livekit-agents' 'python-aiohttp')
runway=('python-livekit-agents')
sarvam=('python-livekit-agents' 'python-numpy' 'python-livekit-plugins-openai' 'python-httpx2')
silero=('python-livekit-agents' 'python-onnxruntime' 'python-numpy')
silma=('python-livekit-agents' 'python-numpy')
simli=('python-livekit-agents')
simplismart=('python-livekit-agents' 'python-numpy')
smallestai=('python-livekit-agents' 'python-numpy')
soniox=('python-livekit-agents')
speechify=('python-livekit-agents' 'python-numpy' 'python-speechify-api' 'python-httpx2')
speechmatics=('python-livekit-agents' 'python-speechmatics-agent-stt' 'python-speechmatics-rt' 'python-speechmatics-voice')
spitch=('python-livekit-agents' 'python-numpy' 'python-spitch')
stepfun=('python-livekit-agents' 'python-numpy' 'python-aiohttp')
synthesia=('python-livekit-agents')
tavus=('python-livekit-agents')
telnyx=('python-livekit-agents' 'python-livekit-api' 'python-aiohttp')
thunderphone=('python-livekit-agents' 'python-numpy' 'python-livekit-plugins-openai')
turn_detector=('python-livekit-agents' 'python-transformers' 'python-numpy' 'python-onnxruntime' 'python-jinja')
typecast=('python-livekit-agents' 'python-numpy')
typesafe=('python-livekit-agents')
ultravox=('python-livekit-agents' 'python-numpy')
upliftai=('python-livekit-agents' 'python-numpy' 'python-socketio' 'python-aiohttp')
vakyam=('python-livekit-agents' 'python-numpy' 'python-websockets')
vlmrun=('python-livekit-agents' 'python-pillow' 'python-livekit-plugins-openai')
xai=('python-livekit-agents' 'python-livekit-plugins-openai' 'python-httpx2')
zoom_ai=('python-livekit-agents')
makedepends=('python-hatchling'
             'python-setuptools'
             'python-build'
             'python-installer'
             'python-wheel')
checkdepends=('python-rimelabs-sdk'
              'python-dotenv'
              'python-scikit-learn'
              'python-pytest'
              'python-pytest-asyncio'
              'python-pytest-asyncio-concurrent'
              'python-jiwer'
              'python-scipy'
              'python-tiktoken'
              'python-pytest-xdist'
              'python-jsonschema'
              'python-mcp'
              'python-boto3'
              'python-aws-sdk-bedrock-runtime'
              'python-aws-sdk-signers'
              'python-beautifulsoup4'
              'python-markdownify'
              'python-azure-ai-voicelive'
              'python-azure-identity'
              'python-sphn')
_name2=plugins-ai-coustics-python
_name2ver=0.3.6
source=("$_repo/archive/refs/tags/$_name0@$pkgver.tar.gz"
        "$_repo/raw/refs/tags/$_name0@$pkgver/$_name1/$_name1-silero/${_name1//-//}/silero/resources/silero_vad.onnx"
        "$_repo/raw/refs/tags/$_name0@$pkgver/tests/long.mp3"
        "$_repo/raw/refs/tags/$_name0@$pkgver/tests/change-sophie.opus"
        "$_repo/raw/refs/tags/$_name0@$pkgver/tests/change-sophie.wav"
        'aws-sdk-0.15.patch'
        'speechify-api-5.patch'
        'sarvam-tests.patch'
        'outdated-tests.patch'
        'opentelemetry-sdk-1.46.patch'
        'environment-tests.patch'
        'room-io-closed-output.patch'
        "$_name2-$_name2ver.tar.gz::https://github.com/livekit/$_name2/archive/refs/tags/v$_name2ver.tar.gz")
source_x86_64=("https://github.com/livekit/$_name2/releases/download/v$_name2ver/build-x86_64-unknown-linux-gnu.zip")
source_aarch64=("https://github.com/livekit/$_name2/releases/download/v$_name2ver/build-aarch64-unknown-linux-gnu.zip")
sha256sums=('ab2203c98b02d71113922ad6a08c082b5e5d7dabca4ff84eb5b9d848f7249232'
            '1a153a22f4509e292a94e67d6f9b85e8deb25b4988682b7e174c65279d8788e3'
            'a420326dbf4f37675bf14ae260fff776aee428ced887fc97e0936c36b96589f6'
            '7a2eb5667dc35714b4cb70324d3722f89580885ee5e51be5f2c793e7893d9a24'
            '16a978d4be2506cca5e25c5b7aa5b0e53451049d979684d9168c1a81beb4babd'
            'fe78e592387a31136ac8621161215f157ef15e5368680f2d110793a5109a2b5e'
            'c2170b90ec228d1fa5277bb6a3ab2beb296622c4333ad450bd788f30164747ed'
            '99e85f9efc023212b4b8f786dd2bbb8269d5738d6d93235746af73c462f12efb'
            '9228df5e8535325e1cd94f77fd1daf86f480b0b225626ef8fcb8b5f9e3edf4b7'
            '60a3afaa1230c21f6dcdcc0710e629d1c718b8d3af7d24c8cbe09bceae252d4a'
            'f417a56fcb02f7866f1c5210a85334d229b78d40c57d26d05ce9ab49d4770f37'
            'c2d98b1aeccf32165d511bf286fb7882647ebf3a3df637244dfad6b8cbff2957'
            '3941b9c346fd7f3174c3f264d1800882d946f22f52e80cf46df0f8faaff1642a')
sha256sums_x86_64=('ffdfdcd13ca11fd6d6986e024b8627b0ca504e45abc4cac5e1fc590d112280a1')
sha256sums_aarch64=('ee5561c2f3ca924cbe460034c50a2b9700e5b0af14191cec492021f71afb87e0')

prepare(){
  cd "${_name0//livekit-/}-$_name0-$pkgver"
  cp -f "$srcdir"/silero_vad.onnx $_name1/$_name1-silero/${_name1//-//}/silero/resources/silero_vad.onnx
  cp -f "$srcdir"/long.mp3 tests/long.mp3
  cp -f "$srcdir"/change-sophie.opus tests/change-sophie.opus
  cp -f "$srcdir"/change-sophie.wav tests/change-sophie.wav
  # Port the aws plugin to aws-sdk-transcribe-streaming and aws-sdk-bedrock-runtime >= 0.13, which moved the async clients to .aio
  patch -Np1 -i ../aws-sdk-0.15.patch
  # Port the speechify plugin to speechify-api 5, which replaced base_url with environment
  patch -Np1 -i ../speechify-api-5.patch
  # Set the sarvam STT stream attributes that the tests' bare instances miss
  patch -Np1 -i ../sarvam-tests.patch
  # Update tests that upstream didn't adapt to the plugins' log and default changes
  patch -Np1 -i ../outdated-tests.patch
  # Port to opentelemetry 1.46, which moved LoggingHandler to opentelemetry-instrumentation-logging and passes timeout_millis to the log processors' shutdown
  patch -Np1 -i ../opentelemetry-sdk-1.46.patch
  # Give the nabrah STT test fixture an event loop, which Python 3.14 no longer creates implicitly, and check only the agents' errors in the background audio test, since libwebrtc logs one when the build machine has no GPU
  patch -Np1 -i ../environment-tests.patch
  # Don't clear the queue of a RoomIO audio output's source once it is closed, which fails and leaves the interrupted playout unfinished
  patch -Np1 -i ../room-io-closed-output.patch
  # Read FieldDescriptor.is_repeated lazily, since protobuf 7 removed FieldDescriptor.label
  sed -i 's/return bool(getattr(fd, "is_repeated", fd.label == fd.LABEL_REPEATED))/return bool(fd.is_repeated if hasattr(fd, "is_repeated") else fd.label == fd.LABEL_REPEATED)/' tests/test_chat_item_proto_coverage.py
  # google-genai 3 removed AsyncClient.__del__
  sed -i 's/mp.setattr(AsyncClient, "__del__", lambda self: None)/mp.setattr(AsyncClient, "__del__", lambda self: None, raising=False)/' tests/test_plugin_google_realtime.py
  # Set __annotate__ too, since Python 3.14 copies it instead of __annotations__ when wrapping the tool
  sed -i '/^    lookup.__annotations__\["query"\] = query_type$/a\    lookup.__annotate__ = lambda _format=1: {"query": query_type, "return": str}' tests/test_plugin_google_realtime.py
  # Let the decoder's waiters, scheduled on the virtual-time event loop, run before the test checks their effect
  sed -i '/^async def test_a_tool_turn_ended_by_generation_complete_alone_closes_once_quiet(/,/^async def /s/^        await decoder.aclose()  .*/&\n        await asyncio.sleep(0)/' tests/test_plugin_google_realtime.py
  # Replace async-timeout with the standard library's asyncio.timeout
  sed -i 's/^from async_timeout import timeout as /from asyncio import timeout as /' $_name1/$_name1-breezeblue/${_name1//-//}/breezeblue/_realtime.py
  # Remove the plugins that aren't packaged and their tests
  rm -rf $_name1/$_name1-{krisp,palabra,spatialreal-ai,spatius} tests/test_krisp_*.py tests/test_plugin_{palabra,spatialreal_ai}.py
  # Remove tests that need docker
  rm -f tests/test_token_mode_e2e.py
  cp -f "$srcdir"/libplugins_ai_coustics_uniffi.so "$srcdir"/$_name2-$_name2ver/src/livekit/plugins/ai_coustics/libplugins_ai_coustics_uniffi.so
}

build() {
  cd "${_name0//livekit-/}-$_name0-$pkgver/$_name0"
  python -m build --wheel --no-isolation
  for _plugin in "${_plugins[@]}"; do
    cd "$srcdir"/${_name0//livekit-/}-$_name0-$pkgver/$_name1/$_name1-$_plugin
    python -m build --wheel --no-isolation
  done
  cd "$srcdir"/$_name2-$_name2ver
  python -m build --wheel --no-isolation
}

check() {
  local pytest_options=(
    -vv
    --disable-warnings
    --unit
    --plugin
    --audio_eot
    --docs
    --deselect tests/test_room.py::TestWaitForParticipant
    --deselect tests/test_room.py::TestWaitForTrackPublication
    --deselect tests/test_room.py::TestWaitForAgent
    --deselect tests/test_plugin_cerebras.py
    --deselect tests/test_plugin_sarvam_stt_live.py
  )
  cd "${_name0//livekit-/}-$_name0-$pkgver"
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer $_name0/dist/*.whl
  for _plugin in "${_plugins[@]}"; do
    test-env/bin/python -m installer $_name1/$_name1-$_plugin/dist/*.whl
  done
  test-env/bin/python -m installer "$srcdir"/$_name2-$_name2ver/dist/*.whl
  test-env/bin/python -P -m pytest tests $_name1/$_name1-aws/tests $_name1/$_name1-hamming/tests $_name1/$_name1-sarvam/tests "${pytest_options[@]}"
}

package_python-livekit-agents() {
  pkgdesc='A powerful framework for building realtime voice AI agents.'
  url='https://github.com/livekit/agents/tree/main/livekit-agents'
  depends=('python'
           'python-certifi'
           'python-livekit'
           'python-livekit-api'
           'python-livekit-protocol'
           'python-livekit-local-inference'
           'python-livekit-blingfire'
           'python-protobuf'
           'python-pyjwt'
           'python-psutil'
           'python-aiohttp'
           'python-typing_extensions'
           'python-docstring-parser'
           'python-colorama'
           'python-av'
           'python-numpy'
           'python-pydantic'
           'python-nest-asyncio'
           'python-opentelemetry-api'
           'python-opentelemetry-sdk'
           'python-opentelemetry-exporter-otlp'
           'python-opentelemetry-instrumentation-logging'
           'python-prometheus_client'
           'python-openai'
           'python-httpx2'
           'python-aiofiles'
           'python-json_repair'
           'python-pyyaml'
           'python-typer'
           'python-click'
           'python-sounddevice'
           'python-watchfiles')
  optdepends=('python-mcp: mcp'
              'python-numpy: codecs'
              'python-pillow: images'
              'python-livekit-plugins-aircaps: aircaps'
              'python-livekit-plugins-anam: anam'
              'python-livekit-plugins-anthropic: anthropic'
              'python-livekit-plugins-assemblyai: assemblyai'
              'python-livekit-plugins-asyncai: asyncai'
              'python-livekit-plugins-atmee: atmee'
              'python-livekit-plugins-avatario: avatario'
              'python-livekit-plugins-avatartalk: avatartalk'
              'python-livekit-plugins-aws: aws'
              'python-livekit-plugins-azure: azure'
              'python-livekit-plugins-baseten: baseten'
              'python-livekit-plugins-bey: bey'
              'python-livekit-plugins-bithuman: bithuman'
              'python-livekit-plugins-bland: bland'
              'python-livekit-plugins-boson-ai: boson-ai'
              'python-livekit-plugins-boson-avatar: boson-avatar'
              'python-livekit-plugins-breezeblue: breezeblue'
              'python-livekit-plugins-cambai: cambai'
              'python-livekit-plugins-cartesia: cartesia'
              'python-livekit-plugins-cerebras: cerebras'
              'python-livekit-plugins-clova: clova'
              'python-livekit-plugins-deepgram: deepgram'
              'python-livekit-plugins-elevenlabs: elevenlabs'
              'python-livekit-plugins-fal: fal'
              'python-livekit-plugins-finesse: finesse'
              'python-livekit-plugins-fishaudio: fishaudio'
              'python-livekit-plugins-fireworksai: fireworksai'
              'python-livekit-plugins-gladia: gladia'
              'python-livekit-plugins-gnani: gnani'
              'python-livekit-plugins-google: google'
              'python-livekit-plugins-groq: groq'
              'python-livekit-plugins-hamming: hamming'
              'python-livekit-plugins-hume: hume'
              'python-livekit-plugins-inworld: inworld'
              'python-livekit-plugins-kalpa: kalpa'
              'python-livekit-plugins-keyframe: keyframe'
              'python-livekit-plugins-langchain: langchain'
              'python-livekit-plugins-lemonslice: lemonslice'
              'python-livekit-plugins-liveavatar: liveavatar'
              'python-livekit-plugins-lmnt: lmnt'
              'python-livekit-plugins-lokutor: lokutor'
              'python-livekit-plugins-meta: meta'
              'python-livekit-plugins-microsoft-ai: microsoft-ai'
              'python-livekit-plugins-minimal: minimal'
              'python-livekit-plugins-minimax: minimax'
              'python-livekit-plugins-mistralai: mistralai'
              'python-livekit-plugins-murf: murf'
              'python-livekit-plugins-nabrah: nabrah'
              'python-livekit-plugins-neuphonic: neuphonic'
              'python-livekit-plugins-nltk: nltk'
              'python-livekit-plugins-nvidia: nvidia'
              'python-livekit-plugins-openai: openai'
              'python-livekit-plugins-palabra: palabra'
              'python-livekit-plugins-perplexity: perplexity'
              'python-livekit-plugins-plivo: plivo'
              'python-livekit-plugins-protoface: protoface'
              'python-livekit-plugins-resemble: resemble'
              'python-livekit-plugins-reson8: reson8'
              'python-livekit-plugins-respeecher: respeecher'
              'python-livekit-plugins-rime: rime'
              'python-livekit-plugins-runway: runway'
              'python-livekit-plugins-rtzr: rtzr'
              'python-livekit-plugins-sarvam: sarvam'
              'python-livekit-plugins-silero: silero'
              'python-livekit-plugins-silma: silma'
              'python-livekit-plugins-simli: simli'
              'python-livekit-plugins-smallestai: smallestai'
              'python-livekit-plugins-simplismart: simplismart'
              'python-livekit-plugins-soniox: soniox'
              'python-livekit-plugins-speechify: speechify'
              'python-livekit-plugins-speechmatics: speechmatics'
              'python-livekit-plugins-spatialreal-ai: spatialreal-ai'
              'python-livekit-plugins-spatius: spatius'
              'python-livekit-plugins-spitch: spitch'
              'python-livekit-plugins-stepfun: stepfun'
              'python-livekit-plugins-synthesia: synthesia'
              'python-livekit-plugins-tavus: tavus'
              'python-livekit-plugins-telnyx: telnyx'
              'python-livekit-plugins-thunderphone: thunderphone'
              'python-livekit-plugins-turn-detector: turn-detector'
              'python-livekit-plugins-typecast: typecast'
              'python-livekit-plugins-typesafe: typesafe'
              'python-livekit-plugins-ultravox: ultravox'
              'python-livekit-plugins-upliftai: upliftai'
              'python-livekit-plugins-vakyam: vakyam'
              'python-livekit-plugins-vlmrun: vlmrun'
              'python-livekit-plugins-gradium: gradium'
              'python-livekit-plugins-xai: xai'
              'python-livekit-plugins-zoom-ai: zoom-ai'
              'python-livekit-plugins-phonic: phonic'
              'python-livekit-plugins-polyai: polyai'
              'python-livekit-plugins-did: did'
              'python-livekit-plugins-fonadalabs: fonadalabs')
  cd "${_name0//livekit-/}-$_name0-$pkgver"
  python -m installer --destdir="$pkgdir" $_name0/dist/*.whl
}

livekit-plugins(){
  for ((i=0; i<${#_plugins[@]}; i++)); do
    local _varname="${_plugins[i]//-/_}"
    declare -n _all_deps="$_varname"

    local _deps=()
    local _optdeps=()
    for dep in "${_all_deps[@]}"; do
      [[ "$dep" == *:* ]] && _optdeps+="${dep@Q} " || _deps+="${dep@Q} "
    done
    unset -n _all_deps

    eval "package_python-$_name1-${_plugins[i]}() {
            pkgdesc=\"${_plugins_pkgdesc[i]}\"
            url=\"$_repo/tree/main/$_name1/$_name1-${_plugins[i]}\"
            depends=('python' $_deps)
            ${_optdeps:+optdepends=($_optdeps)}
            cd \"${_name0//livekit-/}-$_name0-$pkgver/$_name1/$_name1-${_plugins[i]}\"
            python -m installer --destdir=\"\$pkgdir\" dist/*.whl
          }"
  done
}

livekit-plugins

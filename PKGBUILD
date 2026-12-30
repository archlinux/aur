# Maintainer: Yakov Till <yakov.till@gmail.com>

_name=openbrowser-ai
pkgname="python-${_name}"
pkgver=0.1.269
pkgrel=1
pkgdesc="Agentic browser automation for AI agents using raw CDP"
arch=('any')
url="https://github.com/billy-enrizky/openbrowser-ai"
license=('MIT')
depends=(
  'python'
  'python-aiofiles'
  'python-bubus'
  'python-cdp-use'
  'python-click'
  'python-ddgs'
  'python-dotenv'
  'python-filelock'
  'python-httpx'
  'python-jsonschema'
  'python-markdownify'
  'python-numpy'
  'python-pandas'
  'python-pillow'
  'python-psutil'
  'python-pydantic'
  'python-pydantic-settings'
  'python-pyotp'
  'python-rich'
  'python-selectolax'
  'python-websockets'
)
# The agent extra's modal backend and the jev extra's typesafe-sdk have no
# package in the repos or the AUR, so they are not listed.
optdepends=(
  'chromium: Chromium-based browser for browser automation'
  'tesseract: OCR for image CAPTCHA solving'
  'uv: install Chromium automatically when no system browser is present'
  'python-openai: OpenAI, Azure OpenAI, OpenRouter and DeepSeek models'
  'python-anthropic: Anthropic Claude models'
  'python-google-genai: Google Gemini models'
  'python-groq: Groq models'
  'python-ollama: Ollama local models'
  'python-boto3: AWS Bedrock models'
  'python-mcp: MCP SDK stdio transport (OPENBROWSER_MCP_TRANSPORT=sdk)'
  'python-textual: interactive TUI'
  'python-posthog: opt-in telemetry'
  'python-pypdf: PDF handling'
  'python-reportlab: PDF generation'
  'python-imageio: video recording'
  'python-imageio-ffmpeg: video encoding for recordings'
  'python-av: audio decoding for audio CAPTCHA and video recording'
  'python-faster-whisper: local Whisper transcription for audio CAPTCHA solving'
  'python-sherpa-onnx: alternative local speech backend for audio CAPTCHA'
  'python-inquirerpy: interactive template picker in init'
  'python-pyperclip: clipboard output in the DOM extraction playground'
  'python-pyjwt: OAuth PKCE and token handling in the provider broker'
  'python-google-auth-oauthlib: Gmail integration authentication'
  'python-google-api-python-client: Gmail integration API client'
  'python-tiktoken: token counting in the DOM extraction playground'
)
makedepends=('python-build' 'python-installer' 'python-hatchling' 'python-hatch-vcs')
source=("${pkgname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_name::1}/${_name}/${_name//-/_}-${pkgver}.tar.gz")
sha256sums=('268862e5b7020caebcfab760a92469bbf14cc191283d961d276f6db468988b7e')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_name}/json" |
    python -c 'import json, sys; print(json.load(sys.stdin)["info"]["version"])'
}

build() {
  cd "${_name//-/_}-${pkgver}"
  python -m build --wheel --no-isolation
}

# The sdist ships a test suite that needs the full dev extra set and a real
# browser, so this asserts the lean runtime boundary upstream defines instead:
# the CLI and lean MCP server import from a throwaway install root, the CLI
# reports the packaged version, and a real stdio MCP handshake returns exactly
# the four lean tools. The wheel is installed into that root first, because a
# copy already installed elsewhere must not answer for the artifact under test.
check() {
  cd "${_name//-/_}-${pkgver}"
  PKGVER="$pkgver" python - <<'PY'
import json
import os
import pathlib
import subprocess
import sys
import tempfile

wheel = next(pathlib.Path("dist").glob("*.whl"))
expected_version = os.environ["PKGVER"]

with tempfile.TemporaryDirectory() as tmp:
    tmp_path = pathlib.Path(tmp)
    install = subprocess.run(
        [sys.executable, "-m", "installer", f"--destdir={tmp_path / 'root'}", str(wheel)],
        capture_output=True,
        text=True,
    )
    assert install.returncode == 0, install.stderr
    site = next((tmp_path / "root").glob("usr/lib/python3.*/site-packages"))
    env = {
        **os.environ,
        "PYTHONPATH": str(site),
        "OPENBROWSER_ANONYMIZED_TELEMETRY": "false",
        "ANONYMIZED_TELEMETRY": "false",
        "OPENBROWSER_SETUP_LOGGING": "false",
        "XDG_CACHE_HOME": str(tmp_path / "cache"),
        "XDG_CONFIG_HOME": str(tmp_path / "config"),
    }

    def run(args, **kwargs):
        return subprocess.run(
            [sys.executable, *args],
            capture_output=True,
            text=True,
            env=env,
            **kwargs,
        )

    result = run(
        [
            "-c",
            "import openbrowser.cli; import openbrowser.mcp.server; "
            "from openbrowser import BrowserSession, BrowserProfile, DomService, Tools",
        ]
    )
    assert result.returncode == 0, result.stderr

    version = run(["-m", "openbrowser.cli_entry", "--version"])
    assert version.returncode == 0, version.stderr
    assert version.stdout.strip() == expected_version, (version.stdout, version.stderr)

    help_result = run(["-m", "openbrowser.cli_entry", "--help"])
    assert help_result.returncode == 0, help_result.stderr
    assert "Usage:" in help_result.stdout, help_result.stdout[:400]

    messages = [
        {
            "jsonrpc": "2.0",
            "id": 1,
            "method": "initialize",
            "params": {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "package-check", "version": "1"},
            },
        },
        {"jsonrpc": "2.0", "method": "notifications/initialized", "params": {}},
        {"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}},
    ]
    proc = subprocess.Popen(
        [sys.executable, "-m", "openbrowser.mcp"],
        stdin=subprocess.PIPE,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        env=env,
    )
    assert proc.stdin is not None and proc.stdout is not None and proc.stderr is not None
    responses = {}
    try:
        proc.stdin.write("".join(json.dumps(message) + "\n" for message in messages))
        proc.stdin.flush()
        for line in proc.stdout:
            if not line.strip():
                continue
            message = json.loads(line)
            if "result" in message and isinstance(message.get("id"), int):
                responses[message["id"]] = message["result"]
                if len(responses) == 2:
                    break
    finally:
        proc.stdin.close()
        proc.wait(timeout=60)
        stderr = proc.stderr.read()
    assert proc.returncode == 0, (proc.returncode, stderr)
    assert responses.get(1, {}).get("protocolVersion") == "2024-11-05", (responses, stderr)
    tools = responses.get(2, {}).get("tools")
    names = [tool.get("name") for tool in tools] if isinstance(tools, list) else []
    assert names == ["execute_code", "get_status", "reset_browser", "web_search"], (names, stderr)
print("lean imports, cli version/help, stdio MCP handshake passed")
PY
}

package() {
  cd "${_name//-/_}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  # The wheel bundles the LLM and tokens test suites plus the Rust crate's test
  # fixtures in site-packages; pytest is not a runtime dependency, and the
  # fixture .py files are interpreter programs whose top-level await makes
  # bytecode compilation fail noisily on install. None is imported at runtime,
  # and the Rust crate's own tests cannot run here because the native frontend
  # is only built for the platform wheels.
  rm -rf "$pkgdir"/usr/lib/python*/site-packages/openbrowser/llm/tests
  rm -rf "$pkgdir"/usr/lib/python*/site-packages/openbrowser/tokens/tests
  rm -rf "$pkgdir"/usr/lib/python*/site-packages/openbrowser/native_client/rust/tests
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}

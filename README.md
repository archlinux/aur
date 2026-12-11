# comfy-mcp

Local MCP server for ComfyUI, packaged for Arch Linux.

`comfy-mcp` is Comfy Org's first-party local MCP server. It speaks MCP over
stdio and wraps `comfy-cli`, which talks to a running ComfyUI instance. It is
not a network service and does not open a port.

This package installs a self-contained virtual environment under
`/opt/comfy-mcp/venv` with pinned versions of `comfy-mcp` and `comfy-cli`.

## Installation

```sh
makepkg -si
```

The package does not depend on a specific ComfyUI package. It works with:

- `comfyui` (the virtualenv-based AUR package), and
- `comfyui-system` (the system-Python AUR package), and
- a manual ComfyUI checkout.

`comfyui` and `comfyui-system` conflict with each other; this package
deliberately does not depend on either one.

## Configuration

Run the setup helper as your normal user, not as root:

```sh
comfy-mcp-setup
```

The helper looks for a ComfyUI installation using several independent sources:

1. an explicit path passed on the command line;
2. the existing `comfy-cli` configuration, if one is present;
3. a running ComfyUI process, read from `/proc/*/cmdline` (works with systemd,
   a manual launch, or any other launcher);
4. `pacman -Qlq` for `comfyui`, `comfyui-system`, and their `-git` variants;
5. the `_prefix` / `PREFIX` variable in `/usr/bin/comfyui`;
6. common locations such as `/opt/comfyui`, `/usr/lib/comfyui`,
   `~/comfy/ComfyUI`, and `~/ComfyUI`.

It then asks for confirmation:

```text
Detected ComfyUI installation: /path/to/ComfyUI

Not the right path? Provide another path (leave blank to use the auto-detected path):
```

Useful options:

```sh
comfy-mcp-setup --dry-run                 # detect and validate, write nothing
comfy-mcp-setup --yes                     # accept the first detected path
comfy-mcp-setup /path/to/ComfyUI          # explicit path
comfy-mcp-setup /path/to/ComfyUI --dry-run
```

The helper writes the selected workspace to
`~/.config/comfy-cli/config.ini`, then runs `comfy which` to confirm it.

The helper also marks comfy-cli's one-time onboarding nudge as seen before
writing the workspace. Users are therefore not told to run a `comfy` command
that is not on their PATH. `comfy setup` is not required for the MCP server;
it is an optional wizard for Comfy Cloud, authentication, and agent skills.
The bundled comfy-cli is at `/opt/comfy-mcp/venv/bin/comfy`.

## OpenCode configuration

Add the server to `~/.config/opencode/opencode.json`:

```jsonc
{
  "mcp": {
    "servers": {
      "comfy": {
        "type": "local",
        "command": ["/usr/bin/comfy-mcp"],
        "environment": {
          "COMFY_LOCAL_URL": "http://127.0.0.1:8188"
        }
      }
    }
  }
}
```

`COMFY_LOCAL_URL` is optional. It is only needed when ComfyUI does not listen
on the default `127.0.0.1:8188`. Start a new OpenCode session after adding the
entry so the MCP server is loaded.

The wrapper sets `COMFY_BIN` to `/opt/comfy-mcp/venv/bin/comfy`. It does not
set a workspace path and does not assume systemd.

## Bundled comfy-cli

The package installs comfy-cli inside `/opt/comfy-mcp/venv`. It is not exposed
as `/usr/bin/comfy` to avoid conflicts with `python-comfy-cli` and to keep
lifecycle commands scoped. Use the absolute path:

```sh
/opt/comfy-mcp/venv/bin/comfy which
/opt/comfy-mcp/venv/bin/comfy env
```

The optional onboarding wizard can be run with:

```sh
/opt/comfy-mcp/venv/bin/comfy setup --where local --skip-skills --skip-verify
```

## Notes and limitations

- `get_logs` only works when ComfyUI was started by `comfy launch`. When
  ComfyUI runs under systemd, use `journalctl -u comfyui`.
- Lifecycle tools (`launch_comfyui`, `stop_comfyui`, `restart_comfyui`,
  `update_comfyui`, `switch_comfyui_version`) manage a `comfy-cli` workspace.
  They can conflict with a package-managed installation or a systemd service.
  Prefer `systemctl` and `pacman` for lifecycle management.
- The MCP server runs as the user who starts OpenCode. Tools that write into
  the ComfyUI workspace (`install_node`, `download_model`, some output paths)
  may fail if that user cannot write there. Adjust permissions deliberately
  or run those operations as the ComfyUI service user.
- `comfy-mcp` is a beta server with 41 tools. Loading it exposes a large tool
  surface to the model; disable the MCP entry when it is not needed.

## Versions

- `comfy-mcp` 0.11.0
- `comfy-cli` 1.30.0

When bumping the package, update `pkgver` and `_comfy_mcp_version` /
`_comfy_cli_version` in `comfy-mcp.install` together.

## License

`comfy-mcp` is dual-licensed under AGPL-3.0-or-later or a commercial license.
This package uses the AGPL-3.0-or-later option.

# Blenderwright on Arch Linux

In Blender, open **Edit → Preferences → Get Extensions → Install from Disk** and select `/usr/share/blenderwright/blenderwright.zip`. Enable Blenderwright and start its server from the Blenderwright panel in the 3D View sidebar. The extension requires Blender 5.2 or newer.

Configure your MCP client to launch `/usr/bin/blenderwright` over standard input/output. Start with `--toolsets core` for a smaller set of tools, or omit it for the complete toolset. Blenderwright leaves raw Python execution off unless you enable it in Blender.

Update the server through your package manager and reinstall the matching extension ZIP in Blender. For the optional Ollama chat client, install `python-ollama` and run `/usr/bin/python -m blenderwright.ollama_chat` with Ollama running.

This package depends on the MCP Python SDK 1.x (`python-mcp1`), which cannot be installed alongside the system SDK 2.x. See the [Blenderwright documentation](https://blenderwright.holdmybeer.gg/) for client configuration and tool details.

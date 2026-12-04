# MCP for Blender on Arch Linux

For a local Blender installation, open **Edit → Preferences → Add-ons → Install from Disk** and select `/usr/share/mcp-for-blender/blender_mcp.py`. Enable **MCP for Blender** and start the connection from its sidebar panel.

Configure your MCP client to launch `/usr/bin/mcp-for-blender` over standard input/output with no arguments. Upstream's automatic `setup` command configures clients to launch a separate PyPI copy through `uvx` instead.

Update the server through your package manager. If the add-on needs updating, install the new packaged copy into Blender and restart Blender.

This package requires the MCP Python SDK 1.x (`python-mcp1`). The 1.x and 2.x system SDK packages cannot be installed together.

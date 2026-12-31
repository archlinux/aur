config{
  ips = {
    this = "127.0.0.1", -- replace with the IP of the remote PC where http-remote-pc-control is installed
  },
}

-- Needs 1 to 3 modifiers (alt, ctrl, shift, win) and a key: "Alt+1", "Ctrl+Shift+2"
shortcut("Alt+1", "Type text", function()
  typeText("this", "Hello world") -- literally types this text, key by key
end)

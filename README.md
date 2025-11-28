# MCP Kali Connector

This package connects an MCP Agent (Claude / ChatGPT) to a remote Kali Linux
Flask API server and exposes hacking tools like:

- Nmap
- Gobuster
- Dirb
- Hydra
- John
- WPScan
- Nikto
- Enum4Linux

All executed remotely through AI.

## Run

pip install .

kali-mcp --server http://<your-kali-ip>:5000

# qserve

Share any folder over your Wi-Fi in one command. A QR code appears in your terminal — scan it with your phone and download files right in the browser. No app, no cloud, no account.

[中文文档](README_zh.md)

## Demo

```text
$ qserve ~/Downloads
Serving /home/you/Downloads
On this computer : http://127.0.0.1:8000/
On your phone    : http://192.168.1.23:8000/
█████████████████████████████
██ ▄▄▄▄▄ █▀█ ▄▄█▄█▀█ ▄▄▄▄▄ ██
██ █   █ █ ▄█▀▀█▀ ██ █   █ ██
██ █▄▄▄█ ████▄ ██ ▀█ █▄▄▄█ ██
██▄▄▄▄▄▄▄█ ▀▄▀ █▄█ █▄▄▄▄▄▄▄██
██▄▀▀▀▀▀▄▀▄▀▄▀▄██▄▀  ▀▀   ███
██ ▄ █ █▄▄▄▀▀▄▀▀ ▄▄ █▀▄ █▄ ██
██  ▀▄▄█▄▄█ ▀▄▄▄▄█▀ █▄▄██▀▄██
██ █ ▀▀▀▄█ ▄█ ▄█▀▀▄▀ █ ▄▀▄ ██
██▄█▄█▄█▄▄▀  ▄▀▀█▄ ▄▄▄ ▄▄████
██ ▄▄▄▄▄ ██▄▄▄▀▀█  █▄█ ▄ █ ██
██ █   █ ██▄ █▄█ █▄▄▄ ▄ ▄▄ ██
██ █▄▄▄█ ██   ▄█▀█ ▄   ▀ █ ██
██▄▄▄▄▄▄▄█▄████▄▄█▄█▄█▄▄██▄██
▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀
Scan the QR code (same Wi-Fi), or open the link. Ctrl+C stops the server.
```

## Install

Requires Python 3.9+.

```bash
git clone https://github.com/fate-0610/qserve.git
cd qserve
pip install .
```

## Usage

```bash
qserve                # share the current folder (port 8000)
qserve ~/Downloads    # share a specific folder
qserve . -p 9000      # custom port
qserve . -p 0         # auto-pick a free port
```

Keep your phone and computer on the same Wi-Fi. Scan the QR code with the camera app, or type the printed link into the phone's browser. `Ctrl+C` stops the server.

## Troubleshooting

- Phone can't open the link: make sure both devices are on the same Wi-Fi. Guest/public networks often enable "AP isolation", which blocks device-to-device traffic.
- Windows Firewall may prompt on first run: allow access on private networks.
- `cannot listen on port 8000`: another program is using the port — try `-p 9000` or `-p 0`.

## Security note

qserve is read-only but unauthenticated: anyone on your LAN can browse and download the shared folder, including hidden files. Share only what you're happy to expose to the local network, stop the server when done, and never port-forward it to the internet.

## Development

```bash
pip install -e . pytest
pytest
```

## License

[MIT](LICENSE)

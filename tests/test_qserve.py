import threading
import urllib.request

import pytest

import qserve


def test_lan_ip_is_ipv4():
    parts = qserve.lan_ip().split(".")
    assert len(parts) == 4
    assert all(p.isdigit() for p in parts)


def test_serves_files(tmp_path):
    (tmp_path / "hello.txt").write_text("hello qserve", encoding="utf-8")
    server = qserve.make_server(str(tmp_path), 0)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        base = f"http://127.0.0.1:{server.server_port}"
        with urllib.request.urlopen(f"{base}/hello.txt", timeout=5) as resp:
            assert resp.read() == b"hello qserve"
        with urllib.request.urlopen(base + "/", timeout=5) as resp:
            assert b"hello.txt" in resp.read()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


def test_bad_path_exits():
    with pytest.raises(SystemExit):
        qserve.main(["definitely-not-a-folder-xyz"])

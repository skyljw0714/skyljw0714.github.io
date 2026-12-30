from http.client import HTTPConnection, HTTPException
from pathlib import Path
from subprocess import DEVNULL, Popen, STDOUT
import sys
import time


def ready():
    conn = HTTPConnection("127.0.0.1", 8000, timeout=1)
    try:
        conn.request("HEAD", "/index.html")
        return conn.getresponse().status == 200
    except (OSError, HTTPException):
        return False
    finally:
        conn.close()


if not ready():
    script = Path(__file__).resolve().with_name("preview.py")
    log = Path.home() / ".website-preview.log"
    with log.open("ab") as output:
        server = Popen([sys.executable, str(script)], start_new_session=True,
                       stdin=DEVNULL, stdout=output, stderr=STDOUT)
    for _ in range(50):
        time.sleep(0.1)
        if ready():
            break
        if server.poll() is not None:
            raise SystemExit(f"Preview failed. See {log}")
    else:
        raise SystemExit(f"Preview timeout. See {log}")
print("Website preview ready on port 8000")

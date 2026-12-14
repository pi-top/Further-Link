import os
import tempfile
from typing import Optional

from further_link.util.ssl_context import (
    SslFiles,
    cert,
    newer_saved_bundle,
    private_key,
)

VNC_CERTIFICATE_PATH = "/tmp/.further_link.vnc_ssl.pem"


def create_ssl_certificate(pem: Optional[bytes] = None) -> None:
    if pem is None:
        ssl_files = SslFiles()
        saved = newer_saved_bundle(ssl_files)
        pem = saved.pem if saved else cert(ssl_files) + private_key(ssl_files)

    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(VNC_CERTIFICATE_PATH))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(pem)
        os.replace(tmp, VNC_CERTIFICATE_PATH)
    except BaseException:
        os.remove(tmp)
        raise

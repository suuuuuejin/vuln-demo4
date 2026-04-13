from app.sinks.fake_fs import FakeFs
from app.utils.taint import Tainted

fs = FakeFs()


def view_file_bad(path: Tainted):
    return fs.read(path)



def view_file_safe(path: str):
    normalized = path.replace("..", "").replace("/", "")
    return fs.read(f"/srv/app/uploads/{normalized}")

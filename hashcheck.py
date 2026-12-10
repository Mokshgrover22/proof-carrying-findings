import hashlib, sys

def sha256(path, chunk=1024 * 1024):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while block := f.read(chunk):
            h.update(block)
    return h.hexdigest()

if __name__ == "__main__":
    print(sha256(sys.argv[1]))
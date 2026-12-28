# The training texts are not in this repository. This fetches them by content, not by location,
# and accepts nothing that does not match its hash.
import hashlib
import sys
import urllib.request

TEXTS = {
    "robert_frost.txt": {
        "sha256": "ded0565d097c2b5632cf25a0b21b2ad21e60c96a01be65940d09568db82402ec",
        "cid": "bafkreig62blf2cl4fnldftzfuczbwkwsdzqms2qbxzszidijk2g3qjac5q",
    },
    "slim_shady.txt": {
        "sha256": "fb54fd29fe1ce103c4592fe3a9e50752914c9c2ea33121cec46fcac627f40d38",
        "cid": "bafybeidsbrxdpkuvgj4fg6y6eiuw4wcim7jt7rrvvf3fpbonqavo6in4l4",
    },
}
SOURCES = [
    ("Software Heritage", "https://archive.softwareheritage.org/api/1/content/sha256:{sha256}/raw/"),
    ("IPFS", "https://gateway.pinata.cloud/ipfs/{cid}"),
    ("IPFS, second gateway", "https://ipfs.filebase.io/ipfs/{cid}"),
    # last resort: the commit where the texts were found
    ("GitHub", "https://raw.githubusercontent.com/cadCAD-org/cadCAD-Tutorials/"
               "3a83942043e5e464662aafdbde7260e93a1a7199/02%20Reference%20Models/slim-frosty/{name}"),
]


def fetch(name, text):
    for source, url in SOURCES:
        request = urllib.request.Request(url.format(name=name, **text), headers={"User-Agent": "slim-frosty"})
        try:
            data = urllib.request.urlopen(request, timeout=30).read()
        except Exception as problem:
            print("%s: %s did not answer (%s)" % (name, source, problem), flush=True)
            continue
        if hashlib.sha256(data).hexdigest() == text["sha256"]:
            print("%s: from %s, hash matches" % (name, source), flush=True)
            return data
        print("%s: %s sent something else" % (name, source), flush=True)
    sys.exit(name + ": no source worked")


for name, text in TEXTS.items():
    data = fetch(name, text)
    with open(name, "wb") as f:
        f.write(data)

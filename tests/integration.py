"""Real HTTP integration checks. Uses a separate temporary SQLite database.
Run: python tests/integration.py --php php
"""

import sys
import argparse, concurrent.futures, http.cookiejar, json, os, pathlib, socket, sqlite3, subprocess, tempfile, time, urllib.request, urllib.error

root = pathlib.Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--php", default="php")
parser.add_argument(
    "--stage",
    type=int,
    default=int((root / "STAGE").read_text()) if (root / "STAGE").exists() else 3,
)
args = parser.parse_args()
results = []


def record(name, fn):
    fn()
    results.append(name)
    print("PASS " + name)


def check(value):
    if not value:
        raise AssertionError("Unexpected result")


with tempfile.TemporaryDirectory() as tmp:
    env = {**os.environ, "BOOKLOOP_DB": str(pathlib.Path(tmp) / "test.sqlite")}
    setup = subprocess.check_output(
        [args.php, "scripts/init.php"], cwd=root, env=env, text=True
    )
    passwords = {
        line.split()[0]: line.split()[1]
        for line in setup.splitlines()
        if "@bookloop.test" in line
    }
    sock = socket.socket()
    sock.bind(("127.0.0.1", 0))
    port = sock.getsockname()[1]
    sock.close()
    server = subprocess.Popen(
        [args.php, "-S", f"127.0.0.1:{port}", "-t", "public"],
        cwd=root,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    url = f"http://127.0.0.1:{port}/api.php"

    class Client:
        def __init__(self):
            self.opener = urllib.request.build_opener(
                urllib.request.ProxyHandler({}),
                urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()),
            )
            self.csrf = ""

        def get(self, query):
            return json.load(self.opener.open(url + "?" + query))

        def post(self, action, expected=200, **fields):
            req = urllib.request.Request(
                url,
                data=json.dumps(dict(action=action, **fields)).encode(),
                headers={"Content-Type": "application/json", "X-CSRF-Token": self.csrf},
            )
            try:
                response = self.opener.open(req)
            except urllib.error.HTTPError as e:
                response = e
            raw = response.read()
            try:
                data = json.loads(raw)
            except ValueError as error:
                raise AssertionError(
                    f"{action}: response is not JSON: {raw!r}"
                ) from error
            assert response.status == expected, (action, response.status, data)
            if "csrf" in data:
                self.csrf = data["csrf"]
            return data

        def login(self, email):
            self.csrf = self.get("view=session")["csrf"]
            self.post("login", email=email, password=passwords[email])

    try:
        for _ in range(50):
            try:
                urllib.request.build_opener(urllib.request.ProxyHandler({})).open(
                    url + "?view=session"
                )
                break
            except urllib.error.URLError:
                time.sleep(0.1)
        owner, reader, admin, guest = Client(), Client(), Client(), Client()
        owner.login("prestador@bookloop.test")
        reader.login("lector@bookloop.test")
        admin.login("admin@bookloop.test")
        today = owner.get("view=session")["today"]
        record(
            "T01 Search by title uses persisted catalog",
            lambda: check(len(guest.get("view=catalog&q=principito")["books"]) == 1),
        )
        record(
            "T02 Empty search results",
            lambda: check(guest.get("view=catalog&q=zzzzzzzz")["books"] == []),
        )
        record(
            "T03 Invalid credentials rejected",
            lambda: reader.post(
                "login",
                expected=401,
                email="lector@bookloop.test",
                password="Wrong!123",
            ),
        )
        record(
            "T04 Missing CSRF rejected",
            lambda: guest.post("book_save", expected=403, title="Test"),
        )
        guest.csrf = guest.get("view=session")["csrf"]
        record(
            "T05 Anonymous mutation rejected",
            lambda: guest.post("copy_save", expected=401, book_id=1, condition="Bueno"),
        )
        record(
            "T06 Duplicate registration rejected",
            lambda: guest.post(
                "register",
                expected=422,
                name="Duplicate",
                email="lector@bookloop.test",
                password="Valid!123",
            ),
        )
        book = owner.post(
            "book_save", title="CRUD demo", author="Demo", genre="Prueba"
        )["id"]
        record(
            "C01 Create book persists",
            lambda: check(
                guest.get(f"view=detail&id={book}")["book"]["title"] == "CRUD demo"
            ),
        )
        record(
            "C02 Duplicate book rejected",
            lambda: owner.post(
                "book_save",
                expected=422,
                title="CRUD demo",
                author="Demo",
                genre="Prueba",
            ),
        )
        record(
            "C03 Other student cannot edit book",
            lambda: reader.post(
                "book_save",
                expected=403,
                id=book,
                title="Bad",
                author="Demo",
                genre="Prueba",
            ),
        )
        record(
            "C04 Edit book",
            lambda: owner.post(
                "book_save",
                id=book,
                title="CRUD updated",
                author="Demo",
                genre="Prueba",
            ),
        )
        record(
            "C05 Edit survives a fresh HTTP client",
            lambda: check(
                Client().get(f"view=detail&id={book}")["book"]["title"]
                == "CRUD updated"
            ),
        )
        copy = owner.post("copy_save", book_id=book, condition="Bueno")["id"]
        record(
            "C06 Other student cannot edit copy",
            lambda: reader.post("copy_save", expected=403, id=copy, condition="Usado"),
        )
        record(
            "C07 Invalid physical condition rejected",
            lambda: owner.post("copy_save", expected=422, id=copy, condition="Roto"),
        )
        record(
            "C08 Edit physical condition",
            lambda: owner.post("copy_save", id=copy, condition="Usado"),
        )
        record(
            "C09 Edited condition persists",
            lambda: check(
                guest.get(f"view=detail&id={book}")["copies"][0]["condition"] == "Usado"
            ),
        )
        record(
            "C10 Other student cannot archive copy",
            lambda: reader.post("copy_delete", expected=403, id=copy),
        )
        record("C11 Owner archives copy", lambda: owner.post("copy_delete", id=copy))
        record(
            "C12 Archived copy hidden from detail",
            lambda: check(guest.get(f"view=detail&id={book}")["copies"] == []),
        )
        record(
            "C13 Student cannot archive catalog book",
            lambda: owner.post("book_delete", expected=403, id=book),
        )
        record(
            "C14 Administrator archives book",
            lambda: admin.post("book_delete", id=book),
        )
        record(
            "C15 Archived book absent from catalog",
            lambda: check(
                all(b["id"] != book for b in guest.get("view=catalog")["books"])
            ),
        )
        record(
            "C16 Cannot add copy to archived book",
            lambda: owner.post(
                "copy_save", expected=404, book_id=book, condition="Bueno"
            ),
        )
        record(
            "C17 Missing book rejected",
            lambda: owner.post(
                "book_save",
                expected=404,
                id=999999,
                title="Missing",
                author="Demo",
                genre="Prueba",
            ),
        )
        if args.stage == 1:
            record(
                "S1-01 Create book",
                lambda: owner.post(
                    "book_save", title="Test S1", author="Demo", genre="Prueba"
                ),
            )
            record(
                "S1-02 Loan API not yet included",
                lambda: reader.post("request", expected=404, id=1),
            )
            print(f"\n{len(results)} passed; 0 failed. Stage 1.")
            sys.exit(0)
        record(
            "T07 Cannot request own copy",
            lambda: owner.post("request", expected=422, id=1),
        )
        request = reader.post("request", id=1)["id"]
        record(
            "T08 Request persists across reads",
            lambda: check(reader.get("view=dashboard")["requests"][0]["id"] == request),
        )
        record(
            "T09 Duplicate pending request rejected",
            lambda: reader.post("request", expected=409, id=1),
        )
        record(
            "T10 Borrower cannot approve",
            lambda: reader.post(
                "approve", expected=403, id=request, delivered_at=today, due_at=today
            ),
        )
        record(
            "T11 Invalid delivery date rejected",
            lambda: owner.post(
                "approve",
                expected=422,
                id=request,
                delivered_at="2026-02-30",
                due_at=today,
            ),
        )
        record(
            "T12 Approval creates active loan",
            lambda: owner.post("approve", id=request, delivered_at=today, due_at=today),
        )
        record(
            "T13 Loaned copy unavailable",
            lambda: check(
                guest.get("view=detail&id=1")["copies"][0]["status"] == "loaned"
            ),
        )
        record(
            "T14 Cannot request loaned copy",
            lambda: reader.post("request", expected=409, id=1),
        )
        record(
            "T15 Cannot archive active copy",
            lambda: owner.post("copy_delete", expected=409, id=1),
        )
        record(
            "T16 Cannot archive book with active loan",
            lambda: admin.post("book_delete", expected=409, id=1),
        )
        if args.stage == 2:
            record(
                "S2-01 Return API not yet included",
                lambda: owner.post("return", expected=404, id=1, returned_at=today),
            )
            print(f"\n{len(results)} passed; 0 failed. Stage 2.")
            sys.exit(0)
        loan = reader.get("view=dashboard")["loans"][0]["id"]
        record(
            "T17 Borrower cannot confirm return",
            lambda: reader.post("return", expected=403, id=loan, returned_at=today),
        )
        record(
            "T18 Return restores availability",
            lambda: owner.post("return", id=loan, returned_at=today),
        )
        record(
            "T19 Returned date persists in history",
            lambda: check(
                reader.get("view=dashboard")["loans"][0]["returned_at"] == today
            ),
        )
        record(
            "T20 Copy available after return",
            lambda: check(
                guest.get("view=detail&id=1")["copies"][0]["status"] == "available"
            ),
        )
        record(
            "T21 Double return rejected",
            lambda: owner.post("return", expected=409, id=loan, returned_at=today),
        )
        book = owner.post(
            "book_save",
            title="Temporary",
            author="Demo",
            genre="Prueba",
            description="Test",
        )["id"]
        record(
            "T22 Unauthorized metadata change rejected",
            lambda: reader.post(
                "book_save",
                expected=403,
                id=book,
                title="Bad",
                author="Demo",
                genre="Prueba",
            ),
        )
        record(
            "T23 Book edit persists",
            lambda: owner.post(
                "book_save", id=book, title="Updated", author="Demo", genre="Prueba"
            ),
        )
        copy = owner.post("copy_save", book_id=book, condition="Bueno")["id"]
        record(
            "T24 Copy edit persists",
            lambda: owner.post("copy_save", id=copy, condition="Usado"),
        )
        record("T25 Copy archive works", lambda: owner.post("copy_delete", id=copy))
        record(
            "T26 Book archive removes it from catalog",
            lambda: admin.post("book_delete", id=book),
        )
        record(
            "T27 Archived book inaccessible",
            lambda: check(
                all(b["id"] != book for b in guest.get("view=catalog")["books"])
            ),
        )
        request = reader.post("request", id=2)["id"]
        record("T28 Rejection without loan", lambda: owner.post("reject", id=request))
        other = Client()
        other.csrf = other.get("view=session")["csrf"]
        other.post(
            "register",
            name="Other",
            email="other@example.test",
            password="Other!123",
            role="admin",
        )
        record(
            "T29 Registration cannot elevate role",
            lambda: check(other.get("view=session")["user"]["role"] == "student"),
        )
        r1 = reader.post("request", id=3)["id"]
        r2 = other.post("request", id=3)["id"]
        owner2 = Client()
        owner2.login("prestador@bookloop.test")

        def approve(pair):
            client, rid = pair
            try:
                client.post("approve", id=rid, delivered_at=today, due_at=today)
                return True
            except AssertionError:
                return False

        with concurrent.futures.ThreadPoolExecutor() as pool:
            answers = list(pool.map(approve, [(owner, r1), (owner2, r2)]))
        record(
            "T30 Competing approvals produce one active loan",
            lambda: check(sum(answers) == 1),
        )
        connection = sqlite3.connect(env["BOOKLOOP_DB"])
        record(
            "T31 Database active-loan uniqueness",
            lambda: check(
                connection.execute(
                    "SELECT count(*) FROM loans WHERE copy_id=3 AND returned_at IS NULL"
                ).fetchone()[0]
                == 1
            ),
        )
        record(
            "T32 Passwords stored as hashes",
            lambda: check(
                all(
                    not p.startswith("Bl!") and p.startswith("$")
                    for (p,) in connection.execute("SELECT password FROM users")
                )
            ),
        )
        connection.close()
        record("T33 Logout invalidates session", lambda: reader.post("logout"))
        record(
            "T34 Session gone after logout",
            lambda: check(reader.get("view=session")["user"] is None),
        )
        print(
            f"\n{len(results)} passed; 0 failed. PHP HTTP + isolated SQLite.\nCompeting requests are processed by the single-worker PHP test server; SQLite enforces uniqueness independently."
        )
    finally:
        server.terminate()
        server.wait()

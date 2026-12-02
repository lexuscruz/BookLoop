"""Real HTTP integration checks. Uses a separate temporary SQLite database.
Run: python tests/integration.py --php php
"""

import sys
from datetime import date, timedelta
import argparse, concurrent.futures, http.cookiejar, json, os, pathlib, socket, sqlite3, subprocess, tempfile, time, urllib.request, urllib.error

root = pathlib.Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument("--php", default="php")
parser.add_argument(
    "--stage",
    type=int,
    choices=[1, 2, 3],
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
            allowed = (expected,) if isinstance(expected, int) else expected
            assert response.status in allowed, (action, response.status, data)
            self.last_status = response.status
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
        rejected = reader.post("request", id=2)["id"]
        record(
            "L01 Borrower cannot reject",
            lambda: reader.post("reject", expected=403, id=rejected),
        )
        record("L02 Owner rejects request", lambda: owner.post("reject", id=rejected))
        record(
            "L03 Rejected request creates no loan",
            lambda: check(
                all(
                    l["request_id"] != rejected
                    for l in reader.get("view=dashboard")["loans"]
                )
            ),
        )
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
            "L04 Registration cannot grant administrator role",
            lambda: check(other.get("view=session")["user"]["role"] == "student"),
        )
        record(
            "L05 Unrelated student cannot read others' activity",
            lambda: check(other.get("view=dashboard") == {"requests": [], "loans": []}),
        )
        r1 = reader.post("request", id=3)["id"]
        r2 = other.post("request", id=3)["id"]
        tomorrow = (date.fromisoformat(today) + timedelta(days=1)).isoformat()
        yesterday = (date.fromisoformat(today) - timedelta(days=1)).isoformat()
        record(
            "L06 Future delivery rejected",
            lambda: owner.post(
                "approve", expected=422, id=r1, delivered_at=tomorrow, due_at=tomorrow
            ),
        )
        record(
            "L07 Due date before delivery rejected",
            lambda: owner.post(
                "approve", expected=422, id=r1, delivered_at=today, due_at=yesterday
            ),
        )
        owner2 = Client()
        owner2.login("prestador@bookloop.test")

        def competing_approval(pair):
            client, rid = pair
            client.post(
                "approve", expected=(200, 409), id=rid, delivered_at=today, due_at=today
            )
            return client.last_status == 200

        with concurrent.futures.ThreadPoolExecutor() as pool:
            approvals = list(pool.map(competing_approval, [(owner, r1), (owner2, r2)]))
        record(
            "L08 Competing approvals create exactly one loan",
            lambda: check(sum(approvals) == 1),
        )
        with sqlite3.connect(env["BOOKLOOP_DB"]) as connection:
            record(
                "L09 SQLite has one active loan for the copy",
                lambda: check(
                    connection.execute(
                        "SELECT count(*) FROM loans WHERE copy_id=3 AND returned_at IS NULL"
                    ).fetchone()[0]
                    == 1
                ),
            )
            record(
                "L10 Competing pending request rejected automatically",
                lambda: check(
                    connection.execute(
                        "SELECT count(*) FROM requests WHERE copy_id=3 AND status='rejected'"
                    ).fetchone()[0]
                    == 1
                ),
            )
        subprocess.check_output(
            [args.php, "scripts/init.php"], cwd=root, env=env, text=True
        )
        record(
            "L11 Reinitialization preserves the loan",
            lambda: check(len(owner.get("view=dashboard")["loans"]) == 2),
        )
        server.terminate()
        server.wait()
        server = subprocess.Popen(
            [args.php, "-S", f"127.0.0.1:{port}", "-t", "public"],
            cwd=root,
            env=env,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        for _ in range(50):
            try:
                guest.get("view=session")
                break
            except urllib.error.URLError:
                time.sleep(0.1)
        record(
            "L12 Availability persists after server restart",
            lambda: check(
                guest.get("view=detail&id=1")["copies"][0]["status"] == "loaned"
            ),
        )
        if args.stage == 2:
            record(
                "S2-01 Return API not yet included",
                lambda: owner.post("return", expected=404, id=1, returned_at=today),
            )
            print(f"\n{len(results)} passed; 0 failed. Stage 2.")
            sys.exit(0)
        loan = next(
            l for l in owner.get("view=dashboard")["loans"] if l["copy_id"] == 1
        )
        loan_id = loan["id"]
        record(
            "R01 Missing loan rejected",
            lambda: owner.post("return", expected=404, id=999999, returned_at=today),
        )
        record(
            "R02 Borrower cannot confirm return",
            lambda: reader.post("return", expected=403, id=loan_id, returned_at=today),
        )
        record(
            "R03 Unrelated student cannot confirm return",
            lambda: other.post("return", expected=403, id=loan_id, returned_at=today),
        )
        record(
            "R04 Invalid return date rejected",
            lambda: owner.post(
                "return", expected=422, id=loan_id, returned_at="2026-02-30"
            ),
        )
        record(
            "R05 Future return rejected",
            lambda: owner.post(
                "return", expected=422, id=loan_id, returned_at=tomorrow
            ),
        )
        record(
            "R06 Return before delivery rejected",
            lambda: owner.post(
                "return", expected=422, id=loan_id, returned_at=yesterday
            ),
        )
        record(
            "R07 Failed returns preserve loaned status",
            lambda: check(
                guest.get("view=detail&id=1")["copies"][0]["status"] == "loaned"
            ),
        )
        record(
            "R08 Owner confirms return",
            lambda: owner.post("return", id=loan_id, returned_at=today),
        )
        record(
            "R09 Return restores availability",
            lambda: check(
                guest.get("view=detail&id=1")["copies"][0]["status"] == "available"
            ),
        )
        record(
            "R10 History preserves return date",
            lambda: check(
                next(
                    l
                    for l in reader.get("view=dashboard")["loans"]
                    if l["id"] == loan_id
                )["returned_at"]
                == today
            ),
        )
        record(
            "R11 Double return rejected",
            lambda: owner.post("return", expected=409, id=loan_id, returned_at=today),
        )
        request_again = reader.post("request", id=1)["id"]
        record(
            "R12 Returned copy can be lent again",
            lambda: owner.post(
                "approve", id=request_again, delivered_at=today, due_at=today
            ),
        )
        new_loan = next(
            l
            for l in owner.get("view=dashboard")["loans"]
            if l["request_id"] == request_again
        )
        record(
            "R13 Administrator can confirm return",
            lambda: admin.post("return", id=new_loan["id"], returned_at=today),
        )
        record(
            "R14 Multiple loans remain in history",
            lambda: check(
                len(
                    [
                        l
                        for l in reader.get("view=dashboard")["loans"]
                        if l["copy_id"] == 1
                    ]
                )
                == 2
            ),
        )
        with sqlite3.connect(env["BOOKLOOP_DB"]) as connection:
            record(
                "R15 Returned loans have no active index entry",
                lambda: check(
                    connection.execute(
                        "SELECT count(*) FROM loans WHERE copy_id=1 AND returned_at IS NULL"
                    ).fetchone()[0]
                    == 0
                ),
            )
        record(
            "R16 Returned copy may be archived", lambda: owner.post("copy_delete", id=1)
        )
        record(
            "R17 Archive preserves loan history",
            lambda: check(
                len(
                    [
                        l
                        for l in reader.get("view=dashboard")["loans"]
                        if l["copy_id"] == 1
                    ]
                )
                == 2
            ),
        )
        record("R18 Logout succeeds", lambda: reader.post("logout"))
        record(
            "R19 Logout removes authenticated identity",
            lambda: check(reader.get("view=session")["user"] is None),
        )
        try:
            reader.get("view=dashboard")
            raise AssertionError("Private dashboard was exposed after logout")
        except urllib.error.HTTPError as error:
            record(
                "R20 Dashboard protected after logout", lambda: check(error.code == 401)
            )
        print(
            f"\n{len(results)} passed; 0 failed. Stage 3. Real HTTP and isolated SQLite."
        )
    finally:
        server.terminate()
        server.wait()

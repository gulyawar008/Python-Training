import { useEffect, useMemo, useState } from "react";
import { api, readRole } from "./api.js";

const TOKEN_KEY = "library_access_token";
const USER_KEY = "library_user_id";
const JOB_KEY = "library_import_job_id";

function statusLabel(status) {
  if (status === "pending") return "Import accepted. Checking status...";
  if (status === "running") return "Backend is importing";
  if (status === "completed") return "Import finished";
  if (status === "failed") return "Import failed";
  return status;
}

export default function App() {
  const [userId, setUserId] = useState("ADM001");
  const [password, setPassword] = useState("admin123");
  const [token, setToken] = useState(() => sessionStorage.getItem(TOKEN_KEY) || "");
  const [loggedInAs, setLoggedInAs] = useState(() => sessionStorage.getItem(USER_KEY) || "");
  const [file, setFile] = useState(null);
  const [job, setJob] = useState(null);
  const [books, setBooks] = useState([]);
  const [search, setSearch] = useState("CSV Import Demo");
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  const role = useMemo(() => readRole(token), [token]);
  const isAdmin = role === "admin";

  useEffect(() => {
    const savedJobId = sessionStorage.getItem(JOB_KEY);
    if (token && isAdmin && savedJobId) {
      pollJob(savedJobId);
    }
  }, [token, isAdmin]);

  useEffect(() => {
    if (!token || !job || job.status === "completed" || job.status === "failed") {
      return undefined;
    }
    const timer = setInterval(() => pollJob(job.job_id), 1500);
    return () => clearInterval(timer);
  }, [token, job?.job_id, job?.status]);

  async function pollJob(jobId) {
    try {
      const latest = await api(`/imports/${jobId}`, { token });
      setJob(latest);
      if (latest.status === "completed") {
        await loadBooks("CSV Import Demo");
      }
    } catch (err) {
      setError(err.message);
    }
  }

  async function handleLogin(event) {
    event.preventDefault();
    setError("");
    setBusy(true);
    try {
      const data = await api("/login", {
        method: "POST",
        body: { user_id: userId, password },
      });
      sessionStorage.setItem(TOKEN_KEY, data.access_token);
      sessionStorage.setItem(USER_KEY, userId.toUpperCase());
      setToken(data.access_token);
      setLoggedInAs(userId.toUpperCase());
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  }

  function handleLogout() {
    sessionStorage.removeItem(TOKEN_KEY);
    sessionStorage.removeItem(USER_KEY);
    sessionStorage.removeItem(JOB_KEY);
    setToken("");
    setLoggedInAs("");
    setJob(null);
    setBooks([]);
  }

  async function handleUpload(event) {
    event.preventDefault();
    if (!file) {
      setError("Choose a CSV file first");
      return;
    }
    setError("");
    setBusy(true);
    try {
      const formData = new FormData();
      formData.append("file", file);
      const accepted = await api("/books/upload-csv", {
        token,
        method: "POST",
        formData,
      });
      sessionStorage.setItem(JOB_KEY, accepted.job_id);
      setJob({
        job_id: accepted.job_id,
        filename: file.name,
        status: accepted.status,
        created_count: 0,
        error_count: 0,
        errors: [],
        message: accepted.message,
      });
      await pollJob(accepted.job_id);
    } catch (err) {
      setError(err.message);
    } finally {
      setBusy(false);
    }
  }

  async function loadBooks(term = search) {
    setError("");
    try {
      const query = term ? `?search=${encodeURIComponent(term)}` : "";
      const data = await api(`/books/${query}`, { token });
      setBooks(Array.isArray(data.items) ? data.items : []);
    } catch (err) {
      setError(err.message);
    }
  }

  if (!token) {
    return (
      <main className="page">
        <section className="card">
          <h1>Library CSV Import</h1>
          <p>Log in to try background CSV import. Admin can upload. Student can only search books.</p>
          <form onSubmit={handleLogin} className="stack">
            <label>
              User ID
              <input value={userId} onChange={(e) => setUserId(e.target.value)} />
            </label>
            <label>
              Password
              <input
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
              />
            </label>
            <button type="submit" disabled={busy}>
              {busy ? "Logging in..." : "Log in"}
            </button>
          </form>
          <p className="hint">Try ADM001 / admin123 or STU001 / stu123</p>
          {error && <p className="error">{error}</p>}
        </section>
      </main>
    );
  }

  return (
    <main className="page">
      <header className="topbar">
        <div>
          <h1>Library CSV Import</h1>
          <p>
            Signed in as {loggedInAs} ({role || "unknown"})
          </p>
        </div>
        <button type="button" onClick={handleLogout}>
          Log out
        </button>
      </header>

      {error && <p className="error">{error}</p>}

      <section className="card">
        <h2>1. Upload a CSV</h2>
        <p>
          The API saves the file and returns a job id immediately. A background worker then
          reads the CSV and inserts books in chunks of 500.
        </p>
        {isAdmin ? (
          <form onSubmit={handleUpload} className="stack">
            <input
              type="file"
              accept=".csv"
              onChange={(e) => setFile(e.target.files?.[0] || null)}
            />
            <button type="submit" disabled={busy}>
              {busy ? "Uploading..." : "Start import"}
            </button>
            <p className="hint">
              Use <code>frontend/public/sample_books_demo.csv</code> for a quick check.
              Larger files such as <code>sample_books_5000.csv</code> also work.
            </p>
          </form>
        ) : (
          <p className="hint">CSV import is admin only. Log in as ADM001 to upload.</p>
        )}
      </section>

      {job && (
        <section className="card">
          <h2>2. Job status</h2>
          <p>
            <strong>{statusLabel(job.status)}</strong>
          </p>
          <p>Job id: {job.job_id}</p>
          <p>File: {job.filename}</p>
          <p>Status: {job.status}</p>
          {(job.status === "completed" || job.status === "failed") && (
            <p>
              Created: {job.created_count} · Errors: {job.error_count}
            </p>
          )}
          {job.message && <p className="hint">{job.message}</p>}
          {job.errors?.length > 0 && (
            <table>
              <thead>
                <tr>
                  <th>Row</th>
                  <th>Error</th>
                </tr>
              </thead>
              <tbody>
                {job.errors.map((item) => (
                  <tr key={`${item.row}-${item.error}`}>
                    <td>{item.row}</td>
                    <td>{item.error}</td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </section>
      )}

      <section className="card">
        <h2>3. Search imported books</h2>
        <form
          className="row"
          onSubmit={(event) => {
            event.preventDefault();
            loadBooks();
          }}
        >
          <input value={search} onChange={(e) => setSearch(e.target.value)} />
          <button type="submit">Search</button>
        </form>
        <p className="hint">Search is required here because the library already has many books.</p>
        {books.length > 0 && (
          <table>
            <thead>
              <tr>
                <th>Title</th>
                <th>Author</th>
                <th>Price</th>
                <th>Qty</th>
              </tr>
            </thead>
            <tbody>
              {books.map((book) => (
                <tr key={book.book_id}>
                  <td>{book.title}</td>
                  <td>{book.author}</td>
                  <td>{book.price}</td>
                  <td>{book.available_qty}</td>
                </tr>
              ))}
            </tbody>
          </table>
        )}
      </section>
    </main>
  );
}

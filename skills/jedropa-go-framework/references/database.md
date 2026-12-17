# Database (pgx, pgvector, migrations)

Read this before a query, pool, pgvector, or migration change. Postgres, pgvector, a new driver dependency, and every migration are Pause items: ask Ropa first. New dependencies need approval and must have no security alerts.

## Driver

- `github.com/jackc/pgx/v5` with `github.com/jackc/pgx/v5/pgxpool` (latest checked: v5.13.0). Use `pgxpool.Pool`, which is safe for concurrent use. Create one pool at startup and close it on shutdown.
- pgvector values: `github.com/pgvector/pgvector-go` (latest checked: v0.4.1), registered on each connection as its README describes, or passed as a text literal cast to `vector`. Pick one and document it.
- The connection string comes from config (an environment variable read at startup). Never hard-code it, never log it, never commit it.

## Pool settings

Set pool limits explicitly (`MaxConns`, `MinConns`, `MaxConnLifetime`, `MaxConnIdleTime`) from config, and document them. Size them against the database's connection limit and the number of API replicas. Connect with a timeout.

## Queries

- Use parameterized queries (`$1`, `$2`). Never build SQL by concatenating input.
- Always pass a context with a deadline.
- `defer rows.Close()` right after a successful `Query`, and check `rows.Err()` after the loop.
- Wrap errors with context: `fmt.Errorf("find item %s: %w", id, err)`.
- Vector search: keep the distance operator and index type the same as the Python reference unless an approved experiment changes them. Session-only settings (for example `SET hnsw.ef_search`) are set per transaction or connection in code, and documented.
- Read-only data owned by another app stays read-only. Open those queries on a read-only transaction or a read-only session setting when the app owns that rule.

## Migrations

- A migration is a Pause item and needs Ropa's approval.
- Every migration shows its SQL in the PR, has a dry run or a local apply against a disposable database, and has an undo step (a down file or documented reversal).
- Never run migrations against a shared or production database from an agent.
- The migration tool is chosen with Ropa when the first migration is approved. Do not add one silently.

## Tests

Unit tests use a fake store behind an interface. Tests that need real SQL run only against a disposable local Postgres (for example a `pgvector/pgvector` container started for the test), only when `AGENTS.md` says so, and never against a shared, production, or read-only database. Test data is invented text.

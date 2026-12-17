# Handlers

One handler, one route. Standard library only.

```go
// NewRouter returns the API router. Routes use net/http method and path patterns.
func NewRouter(logger *slog.Logger, store Store) http.Handler {
	mux := http.NewServeMux()
	mux.HandleFunc("GET /health", handleHealth)
	mux.Handle("POST /v1/items", createItem(logger, store))
	return logRequests(logger, mux)
}
```

A handler that needs dependencies is built by a function that returns `http.Handler`:

```go
// createItem stores one item from the request body.
func createItem(logger *slog.Logger, store Store) http.Handler {
	return http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		var in itemRequest
		dec := json.NewDecoder(http.MaxBytesReader(w, r.Body, 1<<20))
		dec.DisallowUnknownFields()
		if err := dec.Decode(&in); err != nil {
			writeError(w, http.StatusBadRequest, "invalid request body")
			return
		}
		if err := in.validate(); err != nil {
			writeError(w, http.StatusBadRequest, err.Error())
			return
		}
		out, err := store.CreateItem(r.Context(), in)
		if err != nil {
			logger.ErrorContext(r.Context(), "create item", slog.Any("error", err))
			writeError(w, http.StatusInternalServerError, "internal error")
			return
		}
		writeJSON(w, http.StatusCreated, out)
	})
}
```

Rules:

- Path values: `r.PathValue("id")`.
- Pass `r.Context()` down to every store or client call, so a client disconnect or deadline cancels the work.
- Check every error. Close every response body and every `pgx.Rows`.
- Write JSON with `Content-Type: application/json`.
- Errors to the caller are short and generic. Details go to slog.

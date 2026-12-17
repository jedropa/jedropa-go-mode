# Go doc comments

Put a doc comment on every new or changed exported identifier: packages, functions, methods, types, constants, and variables. Do not document untouched identifiers in a touched file.

Rules (from the official Go doc comment guide, `go.dev/doc/comment`):

- Start the comment with the name of the identifier.
- Write full sentences. Say what it does, not a restatement of the name.
- A package comment starts with `// Package <name>`.

```go
// CreateItem stores one item and returns the stored row, including its id.
func (s *Store) CreateItem(ctx context.Context, in ItemRequest) (Item, error) {
```

```go
// Package httpapi holds the HTTP handlers and routes for the API.
package httpapi
```

Deprecated identifiers get a paragraph starting with `Deprecated:`.

QA rejects a missing doc comment on a new or changed exported identifier, and a comment that no longer describes what the code does. Check locally with `go doc ./...` to see what readers see.

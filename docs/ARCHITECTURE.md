# MARK-I Architecture

MARK-I follows a modular architecture.

```
Target URL
      │
      ▼
Fetcher
      │
      ▼
JS Discovery
      │
      ▼
Downloader
      │
      ▼
Static Analyzer
      │
      ▼
Importance Engine
      │
      ▼
DOCX Report
```

---

## Modules

### Fetcher

Downloads webpage HTML.

### JS Discovery

Discovers JavaScript assets.

### Downloader

Downloads JavaScript files.

### Static Analyzer

Extracts

- Endpoints

- URLs

- Storage

- Authentication

- Administration

### Importance Engine

Assigns scores.

### Reporter

Creates DOCX report.

---

## Design Philosophy

- Modular architecture

- Single responsibility

- Passive analysis

- Prototype before optimization

# Engineering Task Notes
- Fixed case-insensitive city normalization and city aliases.
- Fixed experience parsing to select the lowest accepted years.
- Fixed duplicate detection using normalized company, title and city.
- Implemented search(jobs, city, role_contains, fresher_only).
- Added GET /jobs HTTP API using Python's built-in HTTP server.
- Added city and job title filtering.
- Sorted search results by newest posting date.
- Kept the original tests unchanged; all three pass.
- Did not implement the optional frontend track.

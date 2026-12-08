
# Engineering Task Notes

- Fixed case-sensitive city normalization and city aliases.
- Fixed experience parsing to select the lowest accepted years.
- Fixed duplicate detection for company, title and city.
- Implemented the required search(jobs, city, role_contains, fresher_only) function.
- Added a Python HTTP API at GET /jobs.
- Added city and job title filtering.
- Results are sorted by newest posting date.
- Used Python's built-in HTTP server without external frameworks.
- Kept the original tests unchanged.
- Did not implement the optional frontend track.

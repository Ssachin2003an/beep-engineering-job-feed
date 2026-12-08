# Beep Engineering Task – Job Feed API

A lightweight Python job search API built as part of the Beep Engineering hiring task.

The project processes 325 fictional job postings and provides a searchable fresher-focused job feed.

## Features

- Fresher job filtering based on experience requirements.
- Experience range parsing (e.g. `0-2 yrs`, `1-3 years`).
- Case-insensitive city normalization.
- City aliases such as Bangalore → Bengaluru.
- Duplicate job listing removal.
- Job search by city and role.
- Newest-first job sorting.
- JSON-based HTTP API.
- Error handling for invalid routes and client disconnections.

## Project Structure

```text
job-feed-starter/
│
├── data/
│   └── jobs.json
│
├── jobfeed/
│   ├── __init__.py
│   └── feed.py
│
├── tests/
│   └── test_feed.py
│
├── app.py
├── ISSUE.md
├── NOTES.md
└── README.md
```

## Requirements

- Python 3.10 or higher
- pip
- pytest

## Installation

Clone the repository:

```bash
git clone https://github.com/Ssachin2003an/beep-engineering-job-feed.git
cd beep-engineering-job-feed
```

Install the testing dependency:

```bash
python -m pip install pytest
```

## Run Tests

Execute:

```bash
python -m pytest -q
```

Expected result:

```text
3 passed
```

## Start the API

Run:

```bash
python app.py
```

The server starts at:

```text
http://localhost:8000
```

## API Documentation

### GET /jobs

Returns the available fresher job listings.

Example:

```http
GET /jobs
```

### Filter by City

```http
GET /jobs?city=Pune
```

### Search by Job Role

```http
GET /jobs?q=analyst
```

### Filter by City and Role

```http
GET /jobs?city=Pune&q=analyst
```

### Response Format

```json
{
  "count": 1,
  "jobs": [
    {
      "id": "J156",
      "title": "Data Analyst",
      "company": "Acme Labs",
      "city": "Pune",
      "experience": "0-2 yrs",
      "posted_on": "2026-11-13",
      "url": "https://jobs.example.com/156"
    }
  ]
}
```

## Technologies Used

- Python
- JSON
- HTTP Server
- Pytest

## Testing

The original three provided tests pass without modifying the test files.

Additional manual API checks were performed for:
- City filtering.
- Job title search.
- Fresher job listings.
- City alias normalization.
- JSON API responses.

## Scope

This submission implements the Backend track of the Beep Engineering assignment. The optional Frontend track was not implemented.

All job listings are fictional sample data provided with the assignment.
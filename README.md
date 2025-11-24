# URL Shortener with FastAPI

A simple URL shortener built using FastAPI and SQLAlchemy.

## Features

- Shorten long URLs to compact short codes
- Redirect from short URLs to original URLs
- SQLite database for persistence
- RESTful API

## Setup

1. Clone or download the project.

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the application:
   ```
   uvicorn main:app --reload
   ```

4. Open your browser to `http://localhost:8000` to see the API documentation.

## API Endpoints

### POST /shorten
Shorten a URL.

**Request Body:**
```json
{
  "url": "https://example.com/very/long/url"
}
```

**Response:**
```json
{
  "short_url": "http://localhost:8000/abc123"
}
```

### GET /{short_code}
Redirect to the original URL.

Example: `GET /abc123` redirects to the original URL.

## Usage

1. Start the server as described above.
2. Use a tool like curl or Postman to POST to `/shorten` with a JSON body containing the URL.
3. Use the returned short URL to access the original URL.

## Development

- The database file `urls.db` will be created automatically.
- Short codes are 6 characters long, consisting of letters and digits.
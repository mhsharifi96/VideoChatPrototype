# Video Chat Prototype (Flask)

A minimal Flask + HTML prototype where:

- A video player is shown at the top of the page.
- A simple chat interface is shown below the video.
- User messages are sent to the backend.
- Backend returns a hardcoded sample response.

## Features

- Flask backend with two routes:
  - `GET /` renders the page.
  - `POST /chat` accepts a message and returns a placeholder response.
- Simple frontend using plain HTML, minimal CSS, and vanilla JavaScript.
- No database.
- No AI integration (hardcoded response only).

## Project Structure

```text
FS/
├── app.py
├── README.md
└── templates/
    └── index.html
```

## Requirements

- Python 3.8+
- Flask

## Installation

1. Move into the project directory:

```bash
cd /Users/mohammadhossein/Documents/django/FS
```

2. Install Flask:

```bash
pip install flask
```

## Run

```bash
python3 app.py
```

Open in browser:

- http://127.0.0.1:5000

## API

### `POST /chat`

Request body:

```json
{
  "message": "What is happening in this video?"
}
```

Success response:

```json
{
  "response": "This is a sample response about the video."
}
```

Error response (empty/missing message):

```json
{
  "error": "Message is required."
}
```

## Notes

- Current video source is a public sample MP4 URL in `templates/index.html`.
- To use your own video, replace the `<source src="...">` value in `templates/index.html`.

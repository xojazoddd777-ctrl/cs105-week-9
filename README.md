# murodali-site

Personal website of Khojaev Murodali, built with Flask. Pages: Home, Projects, About, Contact.

## Run

Requires [uv](https://docs.astral.sh/uv/).

```
uv sync
uv run flask --app app run --debug
```

Open http://127.0.0.1:5000

## Add a project

Edit the `PROJECTS` list in `app.py`:

```python
PROJECTS = [
    {"name": "repo-name", "description": "One line about it.", "url": GITHUB_URL + "/repo-name"},
]
```

## Production

```
uv run gunicorn app:app
```

## Layout

```
app.py              routes
templates/          base.html and one template per page
static/css/         style.css
static/js/          main.js (theme toggle)
```

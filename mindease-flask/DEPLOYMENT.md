# Vercel deployment

The Flask app exports a WSGI application from `index.py`, which Vercel detects
when the project root points at this `mindease-flask` directory.

## Configure the Vercel project

1. Import the GitHub repository into Vercel.
2. Set **Root Directory** to `mindease-flask`.
3. Add these Production and Preview environment variables before deploying:

   - `SECRET_KEY`: a long, random secret. Generate one with
     `python -c "import secrets; print(secrets.token_hex(32))"`.
   - `GEMINI_API_KEY`: a key from Google AI Studio. The app still responds with
     general fallback guidance when this is not set.
   - `DATABASE_URL`: a PostgreSQL connection URL for persistent accounts and
     health records. The app accepts `postgres://` and `postgresql://` URLs.
   - `GEMINI_MODEL`: optional; defaults to `gemini-3.8-flash`.

4. Deploy. Vercel serves the Flask app and its static assets from the project.

The app falls back to SQLite under `/tmp` when `DATABASE_URL` is absent, so a
preview can start without a database. Vercel's temporary filesystem is not
persistent; configure PostgreSQL before storing user accounts or health data.

## Local setup

From this directory, create a virtual environment, install `requirements.txt`,
copy `.env.example` to `.env`, and set a local `SECRET_KEY`. Add a Gemini API
key to enable generated guidance. Run the app with `python run.py`.

Never commit `.env`, database files, or real API credentials.

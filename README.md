# Integrating MCP Server with Open Claude

A full-stack demo that connects an authenticated MCP server to an Open Claude client workflow.

This project includes:
- A React + Vite frontend for authentication with Stytch.
- A Python MCP server (FastMCP) with JWT verification.
- A PostgreSQL-backed notes toolset exposed through MCP.

## Project Structure

```text
mcp_server_auth/
  client/        # React frontend (Stytch auth UI)
  mcp_server/    # FastMCP backend + SQLAlchemy models
```

## Features

- Email magic-link login via Stytch.
- JWT-based access control for MCP tools.
- Notes tools:
  - `get_my_notes`
  - `add_note`
  - `delete_user_note`
- OAuth protected resource metadata endpoint:
  - `/.well-known/oauth-protected-resource`

## Tech Stack

- Frontend: React, Vite, React Router, Stytch React SDK
- Backend: Python, FastMCP, Starlette, SQLAlchemy, Stytch SDK
- Database: PostgreSQL

## Prerequisites

- Node.js 18+
- Python 3.11+ (project currently declares 3.14 in `mcp_server/pyproject.toml`)
- PostgreSQL database
- Stytch project (public token + project settings)

## 1) Backend Setup (MCP Server)

```powershell
cd mcp_server
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install fastmcp python-dotenv sqlalchemy psycopg2-binary stytch starlette
```

Create a `.env` file inside `mcp_server/`:

```env
DATABASE_URL=postgresql+psycopg2://USER:PASSWORD@HOST:5432/DB_NAME
STYTCH_DOMAIN=https://test.stytch.com/v1/sessions
STYTCH_PROjECT_ID=your_stytch_project_id
```

Important: The environment variable name above is `STYTCH_PROjECT_ID` (with lowercase `j`) to match the current code.

Run the MCP server:

```powershell
python main.py
```

Server runs on:
- `http://localhost:8080`

## 2) Frontend Setup (Client)

```powershell
cd client
npm install
npm run dev
```

Frontend runs on:
- `http://localhost:5173`

## Stytch Configuration Notes

- The frontend currently initializes Stytch with a hardcoded public token in `client/src/main.jsx`.
- For production, move this token to environment variables (for example, `VITE_STYTCH_PUBLIC_TOKEN`).
- Ensure your Stytch redirect URLs include:
  - `http://localhost:5173/authenticate`

## MCP Tools Exposed

- `get_my_notes`: Returns all notes for the authenticated user.
- `add_note(title, content)`: Creates a note for the authenticated user.
- `delete_user_note(note_title)`: Deletes a user note by title.

## API/OAuth Metadata Endpoint

The server exposes protected-resource metadata at:

- `GET /.well-known/oauth-protected-resource`

## Current Limitations

- CORS is set to allow all origins (`*`) for development convenience.
- Note titles are globally unique in the current database model.
- Some text and naming in tool responses can be polished.

## Recommended Next Improvements

- Move all secrets/tokens to env variables.
- Restrict CORS to trusted origins.
- Add tests for MCP tool behavior and auth flows.
- Add migration management (Alembic) for database schema changes.
- Add Docker setup for one-command local startup.

## License

Add your preferred license here (for example, MIT).

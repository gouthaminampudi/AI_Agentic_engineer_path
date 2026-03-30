# AI Engineering Assistant

A CLI-based AI assistant for engineers with:
- conversation memory
- persona switching
- safe-response behavior
- interaction logging

## Features
- Multi-turn chat
- Personas: mentor, architect, reviewer
- Safe mode to reduce hallucinations
- JSONL logging for observability

## Architecture
User Input -> Prompt Builder -> OpenAI API -> Response -> Logger

## Setup
1. Create virtual environment
2. Install requirements
3. Copy `.env.example` to `.env`
4. Add API key
5. Run `python -m app.main`

## Example Commands
- `/help`
- `/clear`
- `/persona architect`
- `/exit`

## Future Improvements
- Structured JSON outputs
- FastAPI wrapper
- Unit tests for chat behavior
- Retrieval over local files
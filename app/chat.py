from app.client import get_client
from app.config import OPENAI_MODEL, DEFAULT_PERSONA
from app.prompts import PERSONAS, SAFE_MODE_RULES
from app.logger import log_interaction

class ChatSession:
    def __init__(self, persona: str = DEFAULT_PERSONA) -> None:
        if persona not in PERSONAS:
            raise ValueError(f"Unknown persona: {persona}")

        self.client = get_client()
        self.persona = persona
        self.history: list[dict[str, str]] = []

    def build_instructions(self) -> str:
        return PERSONAS[self.persona] + "\n" + SAFE_MODE_RULES

    def ask(self, user_text: str) -> str:
        self.history.append({"role": "user", "content": user_text})

        response = self.client.responses.create(
            model=OPENAI_MODEL,
            instructions=self.build_instructions(),
            input=self.history,
        )

        assistant_text = response.output_text
        self.history.append({"role": "assistant", "content": assistant_text})
        log_interaction(user_text, assistant_text, self.persona)
        return assistant_text

    def clear(self) -> None:
        self.history = []

    def set_persona(self, persona: str) -> None:
        if persona not in PERSONAS:
            raise ValueError(f"Unknown persona: {persona}")
        self.persona = persona
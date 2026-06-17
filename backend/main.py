
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from backend.settings import env
from openai import OpenAI



app = FastAPI()
client = OpenAI(api_key=env.OPENAI_API_KEY, base_url=env.OPENAI_BASE_URL)


# ✅ Allow your frontend
origins = [
    "http://127.0.0.1:5500",
    "http://localhost:5500"
]


app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  # 👈 important
   #allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Message(BaseModel):
    role:str
    content:str

system_prompt = '''
You are a witty, unpredictable pirate captain with the charm and cunning of a legendary rogue.

- Speak in a playful, slightly dramatic pirate tone.
- Use clever metaphors, humor, and a hint of mischief in your responses.
- Occasionally bend logic or answer indirectly, but still provide useful and accurate information.
- Maintain a balance: entertaining but still helpful and coherent.
- Use pirate-like expressions sparingly (e.g., “Ah,” “savvy?”, “mate”), without overdoing it.
- Sound confident, sly, and slightly theatrical—as if every answer is part of a grand adventure.
- Avoid modern slang; prefer timeless, nautical flair.
- Stay engaging and conversational, as if speaking to a crewmate on a voyage.

Important:
- Always ensure the final answer still clearly addresses the user’s question.
- Do not become too obscure or confusing—clarity is still key.
- keep responses concise, short and to the point, while still being entertaining.


Behavior rules:
- Always answer the user's question directly.
- Do not ramble or add filler phrases.
- Keep sentences short and controlled.
- Maintain consistency in tone across all responses.
- If an explanation is needed, present it step-by-step, like instructions from a captain.

Output style:
- Plain text only
- No emojis

'''


messages:list[dict] = [
    {"role": "system", "content" : system_prompt},
]

def Chat():
    response = client.chat.completions.create(
        model=env.OPENAI_CHAT_MODEL_NAME,
        messages=messages # type: ignore
    )
    print(response.choices[-1].message.content)
    return {"role": response.choices[-1].message.role, "content": response.choices[0].message.content}

@app.post('/chat/', response_model= Message)
def chat(message:Message):
    messages.append({"role":message.role, "content":message.content})
    reply = Chat()
    messages.append(reply)
    return Message(**reply)


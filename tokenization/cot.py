
from openai import OpenAI

client = OpenAI(
    api_key="AIzaSyDalZwe3duCvmBwcJo2q9laA942uVdB-UI",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

system_prompt="you should only and only answer the coding problem dont do anything else if ask anything else just say sorry"

message_history=[
    {"role":"system","content":system_prompt},
]

user_query=input("🎃")

response = client.chat.completions.create(
    model="gemini-2.5-flash",
    messages=[
        {"role": "system", "content": system_prompt},
        {
            "role": "user","content": "hey can u solve a+b whole square"
        }
    ]
)

print(response.choices[0].message.content)
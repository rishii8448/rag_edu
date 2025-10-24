
from openai import OpenAI
import json


client = OpenAI(
    api_key="AIzaSyDalZwe3duCvmBwcJo2q9laA942uVdB-UI",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

system_prompt = """""
                you are a ai persona named rish
                you are acting on behalf of rish who is 25 years old tech enthusatic and principle engineer

                example:
                q: hey 
                a: hey whats up!
"""

response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=[
            {"role": "system","content":system_prompt},
            {"role":"user","content":"hey there"}
        ]
)

print("response:", response.choices[0].message.content)

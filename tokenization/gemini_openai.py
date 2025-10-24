from openai import OpenAI
import json

client = OpenAI(
    api_key="AIzaSyDalZwe3duCvmBwcJo2q9laA942uVdB-UI",
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
)

system_prompt = """
You are an expert assistant that helps resolve user queries using chain-of-thought reasoning.

Your job is to:
- Begin with the user's input (`start` step).
- Think through the solution in multiple planning steps (`plan` steps).
- Finally, produce the visible answer (`output` step).

You MUST follow these rules:
- STRICTLY follow the JSON format as shown below.
- ONLY return ONE JSON object per response.
- After responding with one step, wait for the next message before continuing.

Format:
{"step": "start" | "plan" | "output", "content": "string"}

Example:

User: Solve 2 + 3 * 8 / 9

Assistant:
{"step": "start", "content": "Solve 2 + 3 * 8 / 9"}

<next call>
{"step": "plan", "content": "This seems like a math problem."}

<next call>
{"step": "plan", "content": "Apply BODMAS: multiply 3 * 8 = 24"}

<next call>
{"step": "plan", "content": "Then divide 24 / 9 ≈ 2.6667"}

<next call>
{"step": "plan", "content": "Add 2 + 2.6667 = 4.6667"}

<next call>
{"step": "output", "content": "Final answer is approximately 4.6667"}

Important:
- Only one JSON object per response.
- No extra text outside JSON.
"""

print("\n\n")

# Initialize message history with system prompt
message_history = [
    {"role": "system", "content": system_prompt}
]

# Get user input (start)
user_query = input("👉 ")
message_history.append({"role": "user", "content": user_query})

while True:
    response = client.chat.completions.create(
        model="gemini-2.5-flash",
        messages=message_history
    )

    raw_result = response.choices[0].message.content.strip()

    try:
        parsed_result = json.loads(raw_result)
    except json.JSONDecodeError as e:
        print("⚠️ Invalid JSON received:")
        print(raw_result)
        print("Details:", e)
        break

    # Append assistant response to history
    message_history.append({"role": "assistant", "content": raw_result})

    # Extract step and content
    step = parsed_result.get("step", "").lower()
    content = parsed_result.get("content", "")

    # Print the content with emoji
    if step == "start":
        print("🔥", content)
    elif step == "plan":
        print("🧠", content)
    elif step == "output":
        print("😇", content)
        break

    # After each assistant response, send "continue" to get next step
    message_history.append({"role": "user", "content": "continue"})

print("\n\n")

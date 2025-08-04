import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def draft_reply(email_text: str, tone: str = "professional") -> str:
    """Draft a reply to an email in the specified tone."""
    valid_tones = ["professional", "casual", "friendly"]

    if tone not in valid_tones:
        return f"Error: Invalid tone. Choose from {valid_tones}."

    if not email_text.strip():
        return "Error: Empty email provided."

    try:
        prompt = f"Write a {tone} reply to this email:\n\n{email_text}"
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=200
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error generating reply: {str(e)}"

# Example usage
if __name__ == "__main__":
    incoming_email = "Hi, can we reschedule our meeting to next week?"
    print("Professional Reply:")
    print(draft_reply(incoming_email, tone="professional"))

    print("\nCasual Reply:")
    print(draft_reply(incoming_email, tone="casual"))

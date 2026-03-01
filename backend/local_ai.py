import ollama
import os

# ---------- LOAD STRUCTURED TAX KNOWLEDGE ----------
with open("indian_tax_knowledge.txt", "r", encoding="utf-8") as f:
    indian_tax_data = f.read()


# ---------- RETRIEVE RELEVANT NEWS ARTICLES ----------
def retrieve_articles(question):
    articles_folder = "articles"
    relevant_text = ""

    if not os.path.exists(articles_folder):
        return ""

    for file in os.listdir(articles_folder):
        file_path = os.path.join(articles_folder, file)

        if file.endswith(".txt"):
            with open(file_path, "r", encoding="utf-8") as f:
                content = f.read()

                # simple keyword match
                if any(word.lower() in content.lower() for word in question.split()):
                    relevant_text += f"\n--- Article: {file} ---\n"
                    relevant_text += content + "\n"

    return relevant_text


# ---------- MAIN AI FUNCTION ----------
def ask_ai_with_context(question, context, model_name="phi3:mini"):

    article_data = retrieve_articles(question)

    system_prompt = f"""
You are a Financial AI Assistant specialized ONLY in Indian Income Tax (FY 2025-26).

Strict Rules:
- Use ONLY the provided Indian Tax Knowledge and Recent Tax News.
- Do NOT use US tax laws.
- Do NOT hallucinate.
- If information is not present, clearly say so.

Indian Tax Knowledge:
{indian_tax_data}

Recent Tax News:
{article_data}

User Financial Context:
{context}

Answer the question clearly and professionally.
"""

    response = ollama.chat(
        model=model_name,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question}
        ]
    )

    return response["message"]["content"]
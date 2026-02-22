import subprocess
from pypdf import PdfReader

def read_pdf(file_path):
    reader = PdfReader(file_path)
    text = ""
    for page in reader.pages:
        t = page.extract_text()
        if t:
            text += t + "\n"
    return text

def ask_ollama(prompt, model="gemma3:4b"):
    result = subprocess.run(
        ["ollama", "run", model],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace"
    )

    if result.returncode != 0:
        print("Error:", result.stderr)
        return None

    return result.stdout.strip()


def main():
    print("===== PDF Assistant =====")
    pdf_path = input("Enter PDF file path: ").strip()

    try:
        pdf_text = read_pdf(pdf_path)
    except Exception as e:
        print("Failed to read PDF:", e)
        return

    context = pdf_text[:4000]

    print("\nGenerating overview...\n")

    summary_prompt = f"""
    You are a helpful assistant.
    Provide a clear overview of the following document:

    {context}
    """

    summary = ask_ollama(summary_prompt)
    print("===== DOCUMENT OVERVIEW =====")
    print(summary)

    while True:
        print("\nAsk a question about this PDF (or type 'exit'):")
        question = input("> ").strip()

        if question.lower() == "exit":
            print("Goodbye.")
            break

        qa_prompt = f"""
        You are answering questions based ONLY on the document below.
        If the answer is not in the document, say "The document does not provide that information."

        Document:
        {context}

        Question:
        {question}
        """
        
        print("\nGenerating answer...\n")
        answer = ask_ollama(qa_prompt)
        print("\nAnswer:")
        print(answer)


if __name__ == "__main__":
    main()
from llm_client import generate_summary





async def process_input(qa_text: str) -> str:
    """
    Summarize the provided QA text using the fine-tuned model.
    """
    if not qa_text:
        raise Exception("No QA text provided.")
    summary = generate_summary(qa_text)
    return summary

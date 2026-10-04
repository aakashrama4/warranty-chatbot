from backend.preprocessing import load_data
from backend.llm_engine import ask_llm

# Load dataset
df = load_data()


def process_query(user_query):

    try:

        if df.empty:
            return "Dataset could not be loaded."

        # Sample rows for LLM context
        sample_data = df.head(20).to_string()

        # Prompt
        prompt = f"""
        You are an automotive warranty analytics assistant.

        Dataset Columns:
        {list(df.columns)}

        Sample Data:
        {sample_data}

        User Question:
        {user_query}

        IMPORTANT:

        Return response in MARKDOWN format.

        Rules:
        - Use headings
        - Use bullet points
        - Use tables if needed
        - Keep answers business friendly
        - Keep recommendations concise
        - Use proper formatting
        """

        # LLM Response
        response = ask_llm(prompt)

        return response

    except Exception as e:

        return f"Query Processing Error: {str(e)}"
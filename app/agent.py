from langchain_openai import ChatOpenAI

model = ChatOpenAI(
    model="google/gemma-4-e2b",
    api_key="pass",
    temperature=0.1,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    base_url="http://127.0.0.1:1234/v1"
)

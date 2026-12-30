import tiktoken

def chunk_text(
        text: str,
        chunk_size: int = 500,
        overlap=50
):
    if not 0 <= overlap < chunk_size:
        raise ValueError("Invalid overlap")

    encoding = tiktoken.get_encoding("cl100k_base")
    tokens = encoding.encode(text)

    chunks = []
    start = 0

    while start < len(tokens):
        end = start + chunk_size

        chunks.append(
            encoding.decode(tokens[start:end])
        )

        if end >= len(tokens):
            break

        start = end - overlap

    return chunks
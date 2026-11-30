def build_context(retrieved_chunks) -> str:

    chunks = retrieved_chunks

    context_parts = []

    for chunk in chunks:

        source = chunk.payload.get(
            "source",
            "unknown"
        )

        text = chunk.payload.get(
            "text",
            ""
        )

        context_parts.append(
            f"Source: {source}\n\n{text}"
        )

    context = "\n\n------------------\n\n".join(
        context_parts
    )

    return context
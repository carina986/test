"""Minimal example: build a chat prompt with ChatPromptTemplate."""

from langchain_core.prompts import ChatPromptTemplate


def main() -> None:
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", "You are a helpful assistant that answers in {language}."),
            ("human", "{question}"),
        ]
    )

    messages = prompt.format_messages(
        language="简体中文",
        question="什么是 ChatPromptTemplate？",
    )

    for message in messages:
        print(f"[{message.type}] {message.content}")


if __name__ == "__main__":
    main()

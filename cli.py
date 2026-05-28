from src.rag_engine import RAGEngine


def main():
    engine = RAGEngine(docs_path="data/docs")
    print("AI RAG Study Assistant")
    print("Type your question. Type 'exit' to stop.\n")

    while True:
        question = input("Question: ").strip()
        if question.lower() in {"exit", "quit"}:
            break
        if not question:
            continue

        result = engine.answer(question)
        print("\nAnswer:")
        print(result["answer"])
        print("\nSources:")
        for source in result["sources"]:
            print(f"- {source['source']} | score={source['score']}")
        print("-" * 60)


if __name__ == "__main__":
    main()

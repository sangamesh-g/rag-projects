from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

def main():
    print("Hello from rag-applications!\n")
    prompt = ChatPromptTemplate.from_template(
    "Explain {topic}"
    )

    llm = ChatOllama(
    model="llama3:8b"
    )

    parser = StrOutputParser()

    chain = prompt | llm | parser

    while True:

        topic = input("> ")

        if topic == "exit":
            break

        print(
            chain.invoke({
                "topic":topic
            })
        )

if __name__ == "__main__":
    main()

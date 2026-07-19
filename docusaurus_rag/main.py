import ingestion.ingestion as ingestion

def main():
    print("Hello from docusaurus-rag!")

    ingestion.hello()

    ing = ingestion.Ingestion("/home/tamasujvari/repo/documentation", [])
    ing.read(file_extensions=["md", "mdx"])


if __name__ == "__main__":
    main()

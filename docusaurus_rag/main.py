import ingestion.ingestion as ingestion

def main():

    ing = ingestion.Ingestion("/home/tamasujvari/repo/documentation", [])
    _,docs = ing.read(file_extensions=["md", "mdx"])


    embedding = ingestion.Embedding("embeddinggemma:300m")
    embedding.embed_and_store(docs)


    res = embedding.retrive("how to create rag from docusaurus doc")
    print(res)

if __name__ == "__main__":
    main()

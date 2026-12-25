from gk_retriver import load_documents

docs=load_documents()

for name, text in docs.items():

    print(name)

    print(text)

    print("-" * 40)
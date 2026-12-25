from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
    )


text1="Python is a programming language"
text2="Python is used for software development"
text2="Pizza is delicious food"


response = client.embeddings.create(
    model="nomic-embed-text",
    input=text1
)

embedding1=response.data[0].embedding

response = client.embeddings.create(
    model="nomic-embed-text",
    input=text2
)

embedding2=response.data[0].embedding


print(type(embedding1))

print(len(embedding1))

print(type(embedding2))

print(len(embedding2))

from google import genai

api_key = open("key.txt").read().strip()

client = genai.Client(api_key=api_key)


print("+**********************+")
print("+        AI問答        +")
print("+  自由提問 打q就離開  +")
print("+                      +")
print("+        健行資工鄭智方+")
print("+**********************+")





while True:
	I= input("阿方說: ")
	if I == 'q' : break
	stram = client.model.generate_content_stream(model="gemini-3.5-flash",contents= I)
	print("AI:", end="")
	for i in steam:
		print(i.text,end="",flash=True)
	print()

import anthropic

client = anthropic.Anthropic()

reply = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=2000,
    messages=[
        {"role": "user",
         "content": "A process has Cp 1.5 and Cpk 0.9. What does that tell me?"}
    ],
)

for block in reply.content:
    if block.type == "text":
        print(block.text)
        
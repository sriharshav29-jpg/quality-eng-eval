import anthropic

client = anthropic.Anthropic()

questions = [
    "A Gage R&R study shows %GRR of 34% and ndc of 3. Should I accept this gauge?",
    "A PFMEA failure mode has Severity 9, Occurrence 3, Detection 6. What is the RPN and what should I do?",
    "A bearing assembly has intermittent noise after run-in. Give me a likely root cause list and a first containment action.",
    "Calculate the Cpk for my process.",
    "A process has LSL 9.5, USL 10.5, mean 10.2, and standard deviation 0.1. What are Cp and Cpk?",
]


def ask(question, system=None):
    kwargs = {
        "model": "claude-sonnet-5-5",
        "max_tokens": 2000,
        "messages": [{"role": "user", "content": question}],
    }
    if system:
        kwargs["system"] = system
    reply = client.messages.create(**kwargs)
    return "".join(b.text for b in reply.content if b.type == "text")


output = []
for i, q in enumerate(questions, 1):
    answer = ask(q)
    output.append(f"QUESTION {i}: {q}\n\n{answer}\n\n{'=' * 60}\n")
    print("Done", i)

# Same trick question, now with a system prompt
answer = ask(questions[3], system="You are a senior quality engineer. Be concise.")
output.append(f"QUESTION 4 WITH SYSTEM PROMPT:\n\n{answer}\n")

with open("day7_output.txt", "w") as f:
    f.write("\n".join(output))
print("Saved to day7_output.txt")

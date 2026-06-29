questions=[
    {
        "question": "1) What is the capital of Pakistan?",
        "options": ["A) Karachi", "B) Lahore", "C) Islamabad", "D) Peshawar"],
        "answer": "C",
        "fifty_fifty": ["A", "C"]
    },
    {
        "question": "2) Who invented Python programming language?",
        "options": ["A) Elon Musk", "B) Guido van Rossum", "C) Linus Torvalds", "D) Bill Gates"],
        "answer": "B",
        "fifty_fifty": ["B", "D"]
    },
    {
        "question": "3) What is the national animal of Pakistan?",
        "options": ["A) Markhor", "B) Tiger", "C) Lion", "D) Elephant"],
        "answer": "A",
        "fifty_fifty": ["A", "C"]
    }
]
score=0
for i in questions:
    print(i['question'])

    for o in i['options']:
        print(o)

    print()
    p=input('Enter your answer in (A/B/C/D):- ').upper()

    while p not in ['A', 'B', 'C', 'D']:
        p=input('invalid variable plz enter in (A/B/C/D):- ').upper()

    if p==i['answer']:
        print('Correct!')
        print()
        score+=1
    else:
        print(f'Incorrect answer! the correct answer is {i['answer']}')
        break

print()
print(f'Your final score is: {score}')
print("💰 Thanks for playing KBC - Hosted by Silent Emperor 👑")


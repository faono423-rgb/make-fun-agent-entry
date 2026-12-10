import os

ENTRY = (
    'Turn every completed agent task into a shareable Quest Card with a '
    'one-click "Beat this agent" challenge link, so every user\'s win '
    'recruits the next player.'
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)

if __name__ == "__main__":
    main()

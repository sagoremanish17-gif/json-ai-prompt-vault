import json
import os

FILE_NAME = "prompts_database.json"

def load_prompts():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def save_prompt(category, title, prompt):
    data = load_prompts()
    data.append({
        "category": category,
        "title": title,
        "prompt": prompt
    })
    with open(FILE_NAME, "w") as file:
        json.dump(data, file, indent=4)
    print(f"\n[Success] '{title}' permanently saved to {FILE_NAME}!")

def list_prompts():
    data = load_prompts()
    if not data:
        print("\nAbhi koi prompt save nahi hai.")
        return
    print("\n--- Saved AI Prompt Vault ---")
    for idx, item in enumerate(data, 1):
        print(f"{idx}. [{item['category']}] {item['title']} -> {item['prompt']}")

if __name__ == "__main__":
    while True:
        print("\n1. Add New Prompt  |  2. View All Prompts  |  3. Exit")
        choice = input("Option chunein (1/2/3): ")
        
        if choice == "1":
            cat = input("Category (e.g., Cinematic, Reels, Study): ")
            ttl = input("Prompt Title: ")
            prm = input("Full Prompt likhein: ")
            save_prompt(cat, ttl, prm)
        elif choice == "2":
            list_prompts()
        elif choice == "3":
            print("Vault closed.")
            break
        else:
            print("Sahi option chunein.")

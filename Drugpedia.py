# DRUGPEDIA - by Fumani Sambo
import json
import os

# --- LOAD SAVED DRUGS ---
if os.path.exists("drugs.json"):
    with open("drugs.json", "r") as f:
        drugs = json.load(f)
else:
    drugs = {
        "paracetamol": "Pain and fever relief",
        "ibuprofen": "Reduces pain and inflammation",
        "amoxicillin": "Antibiotic for bacterial infections",
        "insulin": "Controls blood sugar in diabetes",
        "metformin": "Lowers blood sugar in type 2 diabetes",
    }

# --- SAVE FUNCTION ---
def save_drugs():
    with open("drugs.json", "w") as f:
        json.dump(drugs, f, indent=4)

print("Welcome to DRUGPEDIA 💊")

while True:
    print("\n--- MENU ---")
    print("1. Search for a drug")
    print("2. See all drugs")
    print("3. Add a new drug")
    print("4. Delete a drug")
    print("5. Quit")

    choice = input("Pick 1, 2, 3, 4 or 5: ")

    if choice == "1":
        name = input("Type the drug name: ").lower()
        if name in drugs:
            print(f"\n{name.upper()}: {drugs[name]}")
        else:
            print("Sorry, Drugpedia doesn't have that drug yet. Add it with option 3!")

    elif choice == "2":
        print("\n--- ALL DRUGS ---")
        for drug in drugs:
            print(f"- {drug}")

    elif choice == "3":
        new_name = input("New drug name: ").lower()
        new_info = input("What does it do? ")
        drugs[new_name] = new_info
        save_drugs()
        print(f"{new_name} added and SAVED! ✅")

    elif choice == "4":
        delete_name = input("Which drug do you want to delete? ").lower()
        if delete_name in drugs:
            del drugs[delete_name]
            save_drugs()
            print(f"{delete_name} deleted! 🗑️")
        else:
            print("That drug is not in Drugpedia!")

    elif choice == "5":
        save_drugs()
        print("Bye! Thanks for using DRUGPEDIA 💊")
        break

    else:
        print("Please pick 1, 2, 3, 4 or 5!")
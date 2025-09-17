"""
Virtual Pet Simulator
---------------------
Author: Your Name
Description:
A command-line simulation where users can care for a virtual pet by feeding,
playing, and performing other actions. The pet has attributes such as happiness,
hunger, and health. Random events and automatic changes make the game dynamic.

Features:
- User can name their pet
- Actions: feed, play, give toy, give medicine
- Automatic hunger/happiness changes as time passes
- Random events (pet finds snack, gets sick, etc.)
- Game ends if hunger, happiness, or health reach critical limits
"""

import random


class Pet:
    def __init__(self, name: str):
        self.name = name
        self.hunger = 50
        self.happiness = 50
        self.health = 100
        self.turns = 0

    # ----------- Actions ----------- #
    def feed(self) -> None:
        self.hunger -= 20
        self.happiness -= 5
        print(f"🍎 {self.name} enjoyed the meal.")
        self._normalize()

    def play(self) -> None:
        self.happiness += 15
        self.hunger += 10
        print(f"🎾 {self.name} had fun playing!")
        self._normalize()

    def give_toy(self) -> None:
        self.happiness += 10
        print(f"🧸 {self.name} is happy with a new toy.")
        self._normalize()

    def give_medicine(self) -> None:
        if self.health < 100:
            self.health += 20
            print(f"💊 {self.name} feels better after the medicine.")
        else:
            print(f"💊 {self.name} is already healthy!")
        self._normalize()

    def show_status(self) -> None:
        print("\n📊 Pet Status")
        print(f"Name: {self.name}")
        print(f"Happiness: {self.happiness}")
        print(f"Hunger: {self.hunger}")
        print(f"Health: {self.health}\n")

    # ----------- Simulation ----------- #
    def tick(self) -> None:
        """Automatic changes each turn."""
        self.turns += 1
        if self.turns % 2 == 0:  # every 2 turns
            self.hunger += 5
            self.happiness -= 3
            if self.hunger > 85:
                self.health -= 5
            print(f"⏳ Time passes... {self.name} feels changes.")
        self._random_event()
        self._normalize()

    def _random_event(self) -> None:
        """30% chance of a random event happening."""
        events = [
            (f"🎁 {self.name} found a snack! Hunger decreases.",
             lambda pet: setattr(pet, "hunger", max(0, pet.hunger - 10))),
            (f"🤢 {self.name} caught a cold. Health decreases.",
             lambda pet: setattr(pet, "health", max(0, pet.health - 20))),
            (f"🎉 {self.name} discovered something fun! Happiness increases.",
             lambda pet: setattr(pet, "happiness", min(100, pet.happiness + 10))),
        ]
        if random.random() < 0.3:
            event_text, effect = random.choice(events)
            effect(self)
            print("🌟 Random Event:", event_text)

    def is_alive(self) -> bool:
        """Check game over conditions."""
        if self.hunger >= 100:
            print(f"💀 {self.name} starved...")
            return False
        if self.happiness <= 0:
            print(f"💀 {self.name} became too sad...")
            return False
        if self.health <= 0:
            print(f"💀 {self.name} became too sick...")
            return False
        return True

    # ----------- Utility ----------- #
    def _normalize(self) -> None:
        """Keep attributes within valid ranges."""
        self.hunger = min(max(self.hunger, 0), 100)
        self.happiness = min(max(self.happiness, 0), 100)
        self.health = min(max(self.health, 0), 100)


def menu() -> str:
    """Display menu and return user choice."""
    print("\n--- Menu ---")
    print("1. Feed Pet")
    print("2. Play with Pet")
    print("3. Give Toy")
    print("4. Give Medicine")
    print("5. Check Status")
    print("6. Quit")
    return input("Choose an option (1-6): ").strip()


def main():
    print("🐾 Welcome to the Virtual Pet Simulator 🐾")
    pet_name = input("Enter your pet's name: ").strip() or "Buddy"
    pet = Pet(pet_name)
    print(f"🎉 Meet {pet.name}!")

    while True:
        choice = menu()

        if choice == "1":
            pet.feed()
        elif choice == "2":
            pet.play()
        elif choice == "3":
            pet.give_toy()
        elif choice == "4":
            pet.give_medicine()
        elif choice == "5":
            pet.show_status()
        elif choice == "6":
            print(f"👋 Goodbye! Thanks for caring for {pet.name}.")
            break
        else:
            print("❌ Invalid choice, try again.")
            continue

        # Progress simulation
        pet.tick()

        if not pet.is_alive():
            print("Game Over.")
            break


if __name__ == "__main__":
    main()
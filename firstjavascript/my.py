class VirtualPet:
    def __init__(self, name="Fluffy"):
        self.name = name
        self.happiness = 50
        self.hunger = 50
        self.actions_taken = 0

    def feed(self):
        """Feed the pet: reduces hunger, slightly reduces happiness."""
        self.hunger -= 15
        self.happiness -= 5
        print(f"\n🍎 You fed {self.name}.")
        self._adjust_status()

    def play(self):
        """Play with the pet: increases happiness, slightly increases hunger."""
        self.happiness += 15
        self.hunger += 5
        print(f"\n🎾 You played with {self.name}.")
        self._adjust_status()

    def status(self):
        """Show the current status of the pet."""
        print(f"\n📊 {self.name}'s Status:")
        print(f"   Happiness: {self.happiness}")
        print(f"   Hunger: {self.hunger}")

    def time_passes(self):
        """Simulate time passing every few actions."""
        self.hunger += 5
        self.happiness -= 3
        print(f"\n⏳ Time passes... {self.name} feels a bit hungrier and less happy.")
        self._adjust_status()

    def check_game_over(self):
        """Check if the game should end."""
        if self.hunger >= 100:
            print(f"\n💀 {self.name} became too hungry. Game Over!")
            return True
        if self.happiness <= 0:
            print(f"\n💀 {self.name} became too sad. Game Over!")
            return True
        return False

    def _adjust_status(self):
        """Keep attributes within the 0–100 range and apply penalties if needed."""
        self.happiness = max(0, min(100, self.happiness))
        self.hunger = max(0, min(100, self.hunger))

        if self.hunger > 80:
            self.happiness -= 5
            print(f"⚠️ {self.name} is very hungry! Happiness decreases.")
            self.happiness = max(0, self.happiness)


def main():
    pet = VirtualPet(name="Buddy")
    print(f"🐾 Welcome to the Virtual Pet Simulator! Meet your pet {pet.name}.")

    while True:
        print("\n--- Menu ---")
        print("1. Feed Pet")
        print("2. Play with Pet")
        print("3. Check Status")
        print("4. Quit")

        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            pet.feed()
        elif choice == "2":
            pet.play()
        elif choice == "3":
            pet.status()
        elif choice == "4":
            print("\n👋 Thanks for playing! Goodbye!")
            break
        else:
            print("❌ Invalid choice. Please select 1-4.")
            continue

        pet.actions_taken += 1

        # Every 2 actions, time passes
        if pet.actions_taken % 2 == 0:
            pet.time_passes()

        # Check game over condition
        if pet.check_game_over():
            break


if __name__ == "__main__":
    main()
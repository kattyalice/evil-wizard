import random

# Base Character class
class Character:
    def __init__(self, name, health, attack_power):
        self.name = name
        self.health = health
        self.attack_power = attack_power
        self.max_health = health  # Store the original health for maximum limit

    def attack(self, opponent):
        attack_damage = random.randint(self.attack_power - 9, self.attack_power + 9)
        new_health = opponent.health - attack_damage
        
        if isinstance(opponent, EvilWizard) and attack_damage > opponent.health:
            opponent.overkill()
            return True

        opponent.health -= attack_damage
        print(f"{self.name} attacks {opponent.name} for {attack_damage} damage!")
        
        if opponent.health <= 0:
            print(f"{opponent.name} has been defeated!")
            
        return False

# Added hit method for single damage attack, helpful for no overkill scenarios
    def hit(self, opponent):
        attack_damage = 1
        new_health = opponent.health - attack_damage
        
        if isinstance(opponent, EvilWizard) and attack_damage > opponent.health:
            opponent.overkill()
            return
        
        opponent.health -= attack_damage
        print(f"{self.name} hit {opponent.name} for {attack_damage} damage!")
        
        if opponent.health == 0:
            print(f"{opponent.name} has been defeated! You win!")
    
    def display_stats(self):
        print(f"{self.name}'s Stats - Health: {self.health}/{self.max_health}, Attack Power: {self.attack_power}")

    # Add your heal method here
    def heal(self):
        health_increase = random.randint(8, 25)
        self.health = min(self.health + health_increase, self.max_health)
        print(f"{self.name} healed for {health_increase}! Current health: {self.health}")

# Warrior class (inherits from Character)
class Warrior(Character):
    def __init__(self, name):
        super().__init__(name, health=140, attack_power=25)  # Boost health and attack power

    # Add your power attack method here
    def power_attack(self, opponent):
        attack_damage = random.randint(self.attack_power * 2, self.attack_power * 3)
        new_health = opponent.health - attack_damage
        
        if isinstance(opponent, EvilWizard) and attack_damage > opponent.health:
            opponent.overkill()
            return
        
        opponent.health -= attack_damage
        print(f"{self.name} performs a Power Attack on {opponent.name} for {attack_damage} damage!")  
        
        if opponent.health == 0:
            print(f"{opponent.name} has been defeated! You win!")  

# Mage class (inherits from Character)
class Mage(Character):
    def __init__(self, name):
        super().__init__(name, health=100, attack_power=35)  # Boost attack power

    # Add your cast spell method here
    def cast_spell(self, opponent):
        attack_damage = random.randint(30, 80)
        new_health = opponent.health - attack_damage
        
        if isinstance(opponent, EvilWizard) and attack_damage > opponent.health:
            opponent.overkill()
            return
        
        opponent.health -= attack_damage
        print(f"{self.name} casts a spell on {opponent.name} for {attack_damage} damage!")
        
        if opponent.health == 0:
            print(f"{opponent.name} has been defeated! You win!")
            
# Archer class (inherits from Character)
class Archer(Character):
    def __init__(self, name):
        super().__init__(name, health=60, attack_power=40)  # Balanced health and attack power
        
    # Add special ability: Quick Shot (double hit)
    def quick_shot(self, opponent):
        attack_damage = (self.attack_power // 2) * 2
        new_health = opponent.health - attack_damage
        
        if isinstance(opponent, EvilWizard) and attack_damage > opponent.health:
            opponent.overkill()
            return
        
        opponent.health -= attack_damage
        print(f"{self.name} performs a Quick Shot on {opponent.name} for {attack_damage} damage!")
        
        if opponent.health == 0:
            print(f"{opponent.name} has been defeated! You win!")
            
    def evade(self):
        print(f"{self.name} prepares to evade the next attack!")
        return True
    
#Paladine class (inherits from Character)
class Paladin(Character):
    def __init__(self, name):
        super().__init__(name, health=200, attack_power=30)  # Balanced health and attack power    
        
    # Add your holy strike method here
    def holy_strike(self, opponent):
        attack_damage = self.attack_power + random.randint(10, 40)
        new_health = opponent.health - attack_damage
        
        if isinstance(opponent, EvilWizard) and attack_damage > opponent.health:
            opponent.overkill()
            return
        
        opponent.health -= attack_damage
        print(f"{self.name} performs a Holy Strike on {opponent.name} for {attack_damage} damage!")
        
        if opponent.health == 0:
            print(f"{opponent.name} has been defeated! You win!")
            
    def divine_shield(self):
        print(f"{self.name} raises a Divine Shield, reducing incoming damage for the next turn!")
        return True

# EvilWizard class (inherits from Character)
class EvilWizard(Character):
    def __init__(self, name):
        super().__init__(name, health=150, attack_power=15)  # Lower attack power
    
    # Evil Wizard's special ability: it can regenerate health
    def regenerate(self):
        self.health += 5  # Lower regeneration amount
        print(f"{self.name} regenerates 5 health! Current health: {self.health}")

    # Added Evil Wizard overkill: can't defeat until health == 0
    def overkill(self):
        print(f"{self.name} swiftly dodges the attack and keeps their ground!")
        
# Function to create player character based on user input
def create_character():
    print("Choose your character class:")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")  # Add Archer
    print("4. Paladin")  # Add Paladin
    
    class_choice = input("Enter the number of your class choice: ")
    name = input("Enter your character's name: ")

    if class_choice == '1':
        return Warrior(name)
    elif class_choice == '2':
        return Mage(name)
    elif class_choice == '3':
        # Added Archer class here
        return Archer(name)
        pass
    elif class_choice == '4':
        # Added Paladin class here
        return Paladin(name)
        pass
    else:
        print("Invalid choice. Defaulting to Warrior.")
        return Warrior(name)

# Battle function with user menu for actions
def battle(player, wizard):
    while wizard.health > 0 and player.health > 0:
        print("\n--- Your Turn ---")
        print("1. Hit (single damage)")
        print("2. Attack (greater random damage)")
        print("3. Use Special Ability")
        print("4. Heal")
        print("5. View Stats")
        
        choice = input("Choose an action: ")

        if choice == '1':
            overkill_triggered = player.hit(wizard)
        elif choice == '2':
            overkill_triggered = player.attack(wizard)
        elif choice == '3':
            # Call the heal method here
            if isinstance(player, Warrior):
                overkill_triggered = player.power_attack(wizard)
            elif isinstance(player, Mage):
                overkill_triggered = player.cast_spell(wizard)
            elif isinstance(player, Archer):
                use_ability = input("Pick from your abilities:\n1. Quick Shot (Double arrow attack)\n2. Evade(Evade the next attack)")
                if use_ability == "1":
                    overkill_triggered = player.quick_shot(wizard)
                elif use_ability == "2":
                    player.evade()
            elif isinstance(player, Paladin):        
                use_ability = input("Pick from your abilities:\n1. Holy Strike (Bonus damage)\n2. Divine Shield (Block the next attack)")
                if use_ability == "1":
                    overkill_triggered = player.holy_strike(wizard)
                elif use_ability == "2":
                    player.divine_shield()
            pass # Implement this    
        elif choice == '4':
            player.heal()
            pass
        elif choice == '5':
            player.display_stats()
            continue
        else:
            print("Invalid choice, try again.")
            continue

        # Evil Wizard's turn to attack and regenerate
        if wizard.health > 0:
            wizard.regenerate()
            wizard.attack(player)

        if player.health <= 0:
            print(f"{player.name} has been defeated!")
            break

# Main function to handle the flow of the game
def main():
    # Character creation phase
    player = create_character()

    # Evil Wizard is created
    wizard = EvilWizard("The Dark Wizard")

    # Start the battle
    battle(player, wizard)

if __name__ == "__main__":
    main()
import random

class Character:
    def __init__(self, name, hp, damage, mana, level, critmultiplier, critchance):
        self.name = name
        self.hp = hp
        self.damage = damage
        self.mana = mana
        self.level = level
        self.critmultiplier = critmultiplier
        self.critchance = critchance

    def attack(self, target):
        chance = random.randint(1, 100)
        
        if chance <= self.critchance:
            final_damage = int(self.damage * self.critmultiplier)
            print(f"Критический удар! {self.name} наносит {final_damage} урона по {target.name}.")
        else:
            final_damage = self.damage
            print(f"{self.name} наносит {final_damage} урона по {target.name}.")
            
        target.take_damage(final_damage)

    def take_damage(self, damage):
        self.hp -= damage
        print(f"У {self.name} осталось {self.hp} HP.")

    def level_up(self):
        self.level += 1
        self.damage += 5
        self.critchance += 5
        print(f"{self.name} повысил уровень до {self.level}! Урон: {self.damage}, Шанс крита: {self.critchance}%.")

warrior = Character("Воин", 120, 25, 10, 1, 2.0, 20)
mage = Character("Маг", 80, 15, 100, 1, 1.5, 30)

print("Бой начинается!")
print("--------------------")

while warrior.hp > 0 and mage.hp > 0:
    warrior.attack(mage)
    if mage.hp <= 0:
        print(f"Победил {warrior.name}!")
        break
        
    mage.attack(warrior)
    if warrior.hp <= 0:
        print(f"Победил {mage.name}!")
        break
        
    print("--------------------")
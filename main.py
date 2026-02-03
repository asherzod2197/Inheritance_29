# 29. Uy ishlari

class Chore:
    def __init__(self, task, done=False):
        self.task = task          # ish nomi
        self.done = done          # bajarilganmi (True/False)

    def is_pending(self):
        """Ish hali bajarilmagan bo‘lsa True qaytaradi"""
        return not self.done

    def __str__(self):
        status = "✅ bajarilgan" if self.done else "⏳ kutilmoqda"
        return f"{self.task:14} | {status}"


# -----------------------------------------------
# Voris sinflar (chiroyli chiqish + emoji)
# -----------------------------------------------

class CleaningChore(Chore):
    def __str__(self):
        status = "🧹 bajarilgan" if self.done else "🧹 kutilmoqda"
        return f"🧹 {self.task:12} → {status}"


class CookingChore(Chore):
    def __str__(self):
        status = "🍳 bajarilgan" if self.done else "🍳 kutilmoqda"
        return f"🍳 {self.task:12} → {status}"


# Qo‘shimcha misol uchun (foydali bo‘lishi mumkin)
class LaundryChore(Chore):
    def __str__(self):
        status = "🧺 bajarilgan" if self.done else "🧺 kutilmoqda"
        return f"🧺 {self.task:12} → {status}"


# --------------------------------------------------
# Bajarilmagan ishlarni chiqarish
# --------------------------------------------------

def show_pending_chores(chores):
    print("\n" + "═" * 55)
    print("         BUGUNGI / HAFTALIK UY ISHLARI         ".center(55))
    print("═" * 55)
    print("Ish turi                  Holati")
    print("─" * 55)

    pending_count = 0
    pending_list = []

    for chore in chores:
        print(chore)
        if chore.is_pending():
            pending_count += 1
            pending_list.append(chore.task)

    print("─" * 55)

    if pending_count == 0:
        print("✅ Hammasi bajarilgan! Ajoyib ish!")
    else:
        print(f"⏳ Bajarilmagan ishlar soni: {pending_count} ta")
        if pending_list:
            print("Bajarilmaganlar:")
            for task in pending_list:
                print(f"  • {task}")

    print("═" * 55 + "\n")


# Test ma'lumotlari
ishlar = [
    CleaningChore("Supurish", False),
    CleaningChore("Chang yig'ish", True),
    CookingChore("Nonushta tayyorlash", True),
    CookingChore("Kechki ovqat", False),
    LaundryChore("Kir yuvish", False),
    CleaningChore("Deraza artish", True),
    CookingChore("Choy damlash", True),
]

show_pending_chores(ishlar)


# Sizning misol qiymatlaringiz bilan:
print("\nSizning misol ishingiz:\n")
misol_ishlar = [
    CleaningChore("Supurish", False),
    CookingChore("Yuvish", True),
]

show_pending_chores(misol_ishlar)

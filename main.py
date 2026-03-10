class IjtimoiyTarmoq:
    jami_foydalanuvchilar = 0

    def __init__(self, ism, username):
        if not self.username_tekshirish(username):
            print("Username faqat lotin harflar va raqamlardan iborat bo'lishi kerak.")
            return

        self.ism = ism
        self.username = username
        self.__postlar = []

        IjtimoiyTarmoq.jami_foydalanuvchilar += 1

    def post_qoshish(self, matn):
        post = {
            "matn": matn,
            "muallif": self.username,
            "like": 0,
            "like_qilganlar": set()
        }
        self.__postlar.append(post)

    def postlarni_korish(self):
        if not self.__postlar:
            print("Postlar mavjud emas")
            return

        for i, post in enumerate(self.__postlar, 1):
            print(f"{i}. {post["matn"]} | {post["like"]}")

        return self.__postlar

    def like_bosish(self, post):
        if post["muallif"] == self.username:
            print("O'z postingizga like bosa olmaysiz!")
            return

        if self.username in post["like_qilganlar"]:
            print("Siz bu postga allaqachon like bosgansiz!")
            return

        post["like_qilganlar"].add(self.username)
        post["like"] += 1

        print("Like qo'shildi")

    @classmethod
    def faol_foydalanuvchilar(cls):
        print(f"Tarmoqdagi jami foydalanuvchilar: {cls.jami_foydalanuvchilar}")

    @staticmethod
    def username_tekshirish(username):
        if not (3 <= len(username) <= 20):
            return False

        if not username.isalnum():
            return False

        return True

user1 = IjtimoiyTarmoq("Javohir", "javoh777")
user2 = IjtimoiyTarmoq("Ozodbek", "ozod555")

user1.post_qoshish("Men bugun 100 misol yechdim")
user1.post_qoshish("Men sport bilan shug'ullanyapman")

user1.postlarni_korish()

IjtimoiyTarmoq.faol_foydalanuvchilar()

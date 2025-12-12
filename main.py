class Talaba:
    def __init__(self, ism, yosh):
        self.ism = ism
        self.yosh = yosh

    def malumot(self):
        return f"Ism: {self.ism}, Yosh: {self.yosh}"

talaba = Talaba("Ali",20)
print(talaba.malumot())

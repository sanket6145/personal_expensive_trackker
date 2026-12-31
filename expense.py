class expense:

    def __init__(self,title,amount,category, date,description=""):
        self.title = title
        self.amount = amount
        self.category = category
        self.date = date
        self.description = description

    def validate(self):

        if not self.title.strip():
            return False
        if self.amount <=0:
            return False

        if not self.category.strip():
            return False

        if not self.date:
            return False

        return True

    def get_detaile(self):
        return {
            "title":self.title,
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
            "description": self.description
        }
        
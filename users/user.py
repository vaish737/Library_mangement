class User:
    def __init__(self, user_name, id):
        self.user_name = user_name
        self.id = id
        self.borrowed_books = {}

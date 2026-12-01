


























































# items = []

# def next_id() -> int:
#     if not items:
#         return 1
#     return max(item.id for item in items) + 1

# class LibraryItem:
#     def __init__(self, item_id: int, title: str):
#         self.id = item_id
#         self.title = title

#     def summary(self) -> str:
#         return self.title

# class Book(LibraryItem):
#     def __init__(self, item_id: int, title: str, author: str, pages: int):
#         super().__init__(item_id, title)
#         self.author = author
#         self.pages = pages

#     def summary(self) -> str:
#         return f"Книга: «{self.title}» — {self.author} ({self.pages} стр.)"

# class Magazine(LibraryItem):
#     def __init__(self, item_id: int, title: str, issue: int):
#         super().__init__(item_id, title)
#         self.issue = issue

#     def summary(self) -> str:
#         return f"Журнал: «{self.title}», выпуск {self.issue}"

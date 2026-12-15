from datetime import datetime
import threading, time

#Q9 
class InvalidPriceError(Exception):
    pass
#Q1 Class + Constructor
class book:
    def __init__(self, book_id, title, price):
        self.book_id = book_id
        self.title = title
        self.price = price
        self.added_date = datetime.now().strftime("%Y-%m-%d")
        
    @property
    def price(self):
        return self._price
    
    @price.setter
    def price(self, x):
        if x < 0:
            raise InvalidPriceError("Price cannot be negative ")
        self._price = x
        
    def get_category(self):
        return helper.calc(self.price)
    
    def show(self):
        print(self.book_id, self.title, self.price, self.get_category(), self.added_date)
    
class EBook(book):
    def get_category(self):
        return "Digital -" + helper.calc(self.price)
    
class Library:
    def __init__(self):
        self.books =[]
        
    def add(self, obj):
        self.books.append(obj)
    
    def show_all(self):
        for b in self.books:
            b.show()
            
def report(lib):
    print("\ngenerating report..")
    time.sleep(1)
    lib.show_all()
    
lib = Library()

try:
    bid = input("enter book id:")
    t = input("enter title:")
    p = int(input("enter price:"))
    b1 = book(bid, t, p)
    lib.add(b1)
except Exception as e:
    print("error:", e)
    
t1 = threading.Thread(target=report, args=(lib,))
t1.start()
t1.join()